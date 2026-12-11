"""Builds a personal wger routine for a beginner or intermediate from a few answers.

The plan is an ordinary wger routine (Routine -> Day -> Slot -> SlotEntry with sets/reps/rest configs), so it shows
up in the training calendar, the gym mode and the logs like any routine made by hand.
"""

import datetime
from dataclasses import dataclass

from django.db import transaction
from django.utils.translation import gettext as _

from wger.exercises.models import Exercise
from wger.manager.models import (
    Day,
    MaxRepetitionsConfig,
    RepetitionsConfig,
    RestConfig,
    RiRConfig,
    Routine,
    SetsConfig,
    Slot,
    SlotEntry,
)
from wger.manager.models.abstract_config import OperationChoices

from .catalogue import EXERCISES
from .models import GeneratedPlan

LEVELS = ('beginner', 'intermediate')
GOALS = ('strength', 'muscle', 'fitness')
EQUIPMENT = ('bodyweight', 'dumbbells', 'gym')
DAYS = (2, 3, 4, 5)

REP_UNIT_REPS = 1
REP_UNIT_SECONDS = 3
TIMED = {'plank', 'side_plank', 'mountain_climber', 'jumping_jack'}
ISOLATION = {'arms_bi', 'arms_tri', 'shoulders', 'calves', 'quads', 'hamstrings'}

# What each kind of training day contains, in order. Each entry is a movement pattern from catalogue.py.
FULL_A = ['squat', 'push_h', 'pull_h', 'hinge', 'core']
FULL_B = ['hinge', 'push_v', 'pull_v', 'lunge', 'core']
FULL_C = ['squat', 'push_h', 'pull_h', 'lunge', 'cardio']
UPPER = ['push_h', 'pull_h', 'push_v', 'pull_v', 'arms_bi', 'arms_tri']
LOWER = ['squat', 'hinge', 'lunge', 'hamstrings', 'calves', 'core']
PUSH = ['push_h', 'push_v', 'shoulders', 'arms_tri', 'core']
PULL = ['pull_v', 'pull_h', 'shoulders', 'arms_bi', 'core']
LEGS = ['squat', 'hinge', 'lunge', 'quads', 'calves']
EXTRA = {'A': 'arms_bi', 'B': 'shoulders', 'C': 'arms_tri'}  # intermediates do one more exercise on full-body days

# If nothing fits a pattern (e.g. no biceps exercise without equipment), these are tried next.
FALLBACK = {
    'hamstrings': ['hinge'], 'quads': ['squat', 'lunge'], 'shoulders': ['push_v'], 'arms_tri': ['push_v', 'push_h'],
    'arms_bi': ['pull_h', 'pull_v'], 'pull_v': ['pull_h'], 'push_v': ['push_h'], 'calves': ['lunge'],
    'cardio': ['core'], 'lunge': ['squat'], 'hinge': ['squat'],
}

# Equipment people can use with each answer, best first.
EQUIPMENT_ORDER = {'bodyweight': ['bodyweight'], 'dumbbells': ['dumbbells', 'bodyweight'],
                   'gym': ['gym', 'dumbbells', 'bodyweight']}


def _day_names():
    # Day names in wger are at most 20 characters
    return {
        'A': _('Full body A'), 'B': _('Full body B'), 'C': _('Full body C'),
        'U1': _('Upper body A'), 'L1': _('Lower body A'), 'U2': _('Upper body B'), 'L2': _('Lower body B'),
        'PUSH': _('Push'), 'PULL': _('Pull'), 'LEGS': _('Legs'),
    }


def week_layout(days: int, level: str, equipment: str = 'gym') -> list[str | None]:
    """Seven entries, Monday first: the kind of training day, or None for a rest day."""
    if days == 2:
        return ['A', None, None, 'B', None, None, None]
    if days == 3:
        return ['A', None, 'B', None, 'C', None, None]
    # Beginners without equipment have too few easy upper-body exercises for split days: full body instead
    if level == 'beginner' and (days == 5 or equipment == 'bodyweight'):
        return ['A', 'B', None, 'C', 'A', None, None] if days == 4 else ['A', 'B', 'C', None, 'A', 'B', None]
    if days == 4:
        return ['U1', 'L1', None, 'U2', 'L2', None, None]
    return ['U1', 'L1', None, 'PUSH', 'PULL', 'LEGS', None]


def day_patterns(kind: str, level: str) -> list[str]:
    patterns = {'A': FULL_A, 'B': FULL_B, 'C': FULL_C, 'U1': UPPER, 'U2': UPPER, 'L1': LOWER, 'L2': LOWER,
                'PUSH': PUSH, 'PULL': PULL, 'LEGS': LEGS}[kind]
    patterns = list(patterns)
    if kind in EXTRA and level == 'intermediate':
        patterns.append(EXTRA[kind])
    if level == 'beginner':
        patterns = patterns[:5]
    return patterns


@dataclass
class Prescription:
    sets: int
    reps_min: int
    reps_max: int
    rest: int
    rir: int | None
    timed: bool


def prescription(goal: str, level: str, entry: dict) -> Prescription:
    beginner = level == 'beginner'
    if entry['key'] in TIMED:
        seconds = 30 if beginner else 45
        return Prescription(3, seconds, seconds, 45 if goal == 'fitness' else 60, None, True)
    if goal == 'strength':
        sets, low, high, rest = (3, 6, 8, 120) if beginner else (4, 4, 6, 150)
    elif goal == 'muscle':
        sets, low, high, rest = (3, 8, 12, 90) if beginner else (4, 8, 12, 90)
    else:
        sets, low, high, rest = (2, 12, 15, 60) if beginner else (3, 12, 15, 45)
    if entry['pattern'] in ISOLATION or entry['pattern'] == 'core':
        low, high = max(low, 10), max(high, 15)
        sets = min(sets, 3)
        rest = min(rest, 75)
    rir = None if beginner else (2 if goal != 'fitness' else None)
    return Prescription(sets, low, high, rest, rir, False)


class Picker:
    """Chooses exercises: right equipment and level, existing in this database, little repetition."""

    def __init__(self, level: str, equipment: str, exercises_by_uuid: dict):
        self.level = level
        self.equipment = EQUIPMENT_ORDER[equipment]
        self.available = [e for e in EXERCISES if e['uuid'] in exercises_by_uuid]
        self.used: dict[str, int] = {}

    def _candidates(self, pattern, any_level):
        found = [e for e in self.available if e['pattern'] == pattern and e['equipment'] in self.equipment]
        if self.level == 'beginner' and not any_level:
            found = [e for e in found if e['level'] == 1]
        return found

    def pick(self, pattern: str, taken_today: set) -> dict | None:
        # Beginners get an easier movement of a related pattern (e.g. rows instead of pull-ups), never a hard one:
        # a slot with nothing easy enough is left out.
        for any_level in (False,) if self.level == 'beginner' else (False, True):
            for p in [pattern] + FALLBACK.get(pattern, []):
                options = [e for e in self._candidates(p, any_level) if e['key'] not in taken_today]
                if options:
                    def score(e):
                        equip_rank = self.equipment.index(e['equipment'])
                        level_fit = 0 if (self.level == 'intermediate') == (e['level'] == 2) else 1
                        return (self.used.get(e['key'], 0), equip_rank, level_fit, EXERCISES.index(e))

                    choice = min(options, key=score)
                    self.used[choice['key']] = self.used.get(choice['key'], 0) + 1
                    return choice
        return None


def describe(level, goal, equipment, days):
    levels = {'beginner': _('Beginner'), 'intermediate': _('Intermediate')}
    goals = {'strength': _('Get stronger'), 'muscle': _('Build muscle'), 'fitness': _('Get fit and lose fat')}
    kit = {'bodyweight': _('No equipment'), 'dumbbells': _('Dumbbells at home'), 'gym': _('Gym')}
    lines = [
        _('Made by the plan wizard: %(level)s, %(goal)s, %(kit)s, %(days)d days a week.') % {
            'level': levels[level], 'goal': goals[goal].lower(), 'kit': kit[equipment].lower(), 'days': days},
        '',
        _('Warm up for 5-10 minutes before each session (brisk walk, bike, mobility).'),
        _('Choose a weight you can lift for the lower number of reps with good form. When you reach the higher '
          'number in every set, add a little weight next time.'),
    ]
    if level == 'beginner':
        lines.append(_('Focus on learning the movements: watch the videos and stop 2-3 reps before failure.'))
    else:
        lines.append(_('RiR = reps in reserve: finish each set with that many reps still in the tank.'))
    lines.append(_('Rest days matter: sleep well and walk on rest days. Stop if you feel pain.'))
    return '\n'.join(lines)


def routine_name(days, layout):
    if 'U1' in layout and 'PUSH' in layout:
        split = _('Upper/Lower+PPL')
    elif 'U1' in layout:
        split = _('Upper/Lower')
    else:
        split = _('Full body')
    return (_('%(split)s %(days)d×/week') % {'split': split, 'days': days})[:25]


@transaction.atomic
def create_plan(user, level: str, goal: str, equipment: str, days: int, weeks: int = 8) -> GeneratedPlan:
    if level not in LEVELS or goal not in GOALS or equipment not in EQUIPMENT or days not in DAYS:
        raise ValueError('invalid answers')
    by_uuid = {str(e.uuid): e for e in Exercise.objects.filter(uuid__in=[x['uuid'] for x in EXERCISES])}
    if len(by_uuid) < 10:
        raise LookupError('exercise database not synchronised')

    layout = week_layout(days, level, equipment)
    names = _day_names()
    start = datetime.date.today()
    routine = Routine.objects.create(
        user=user,
        name=routine_name(days, layout),
        description=describe(level, goal, equipment, days),
        start=start,
        end=start + datetime.timedelta(weeks=weeks) - datetime.timedelta(days=1),
        fit_in_week=False,
    )
    picker = Picker(level, equipment, by_uuid)
    for order, kind in enumerate(layout, start=1):
        if kind is None:
            Day.objects.create(routine=routine, order=order, is_rest=True, name='')
            continue
        day = Day.objects.create(routine=routine, order=order, name=names[kind][:20])
        taken = set()
        slot_order = 0
        for pattern in day_patterns(kind, level):
            entry = picker.pick(pattern, taken)
            if entry is None:
                continue
            taken.add(entry['key'])
            slot_order += 1
            rx = prescription(goal, level, entry)
            slot = Slot.objects.create(day=day, order=slot_order)
            slot_entry = SlotEntry.objects.create(
                slot=slot,
                exercise=by_uuid[entry['uuid']],
                order=1,
                repetition_unit_id=REP_UNIT_SECONDS if rx.timed else REP_UNIT_REPS,
                weight_rounding=1 if equipment != 'gym' else 2.5,
            )
            common = {'slot_entry': slot_entry, 'iteration': 1, 'operation': OperationChoices.REPLACE}
            SetsConfig.objects.create(value=rx.sets, **common)
            RepetitionsConfig.objects.create(value=rx.reps_min, **common)
            if rx.reps_max > rx.reps_min:
                MaxRepetitionsConfig.objects.create(value=rx.reps_max, **common)
            RestConfig.objects.create(value=rx.rest, **common)
            if rx.rir is not None:
                RiRConfig.objects.create(value=rx.rir, **common)
    return GeneratedPlan.objects.create(user=user, routine=routine, level=level, goal=goal, equipment=equipment,
                                        days_per_week=days)
