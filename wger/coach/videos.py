"""Curated YouTube demonstrations for the coach's exercises (catalogue.py), one in English and one in Italian.

Every video was checked to exist and allow embedding (YouTube oEmbed) when this file was written.
People can add more from the exercise page; these are loaded by `manage.py coach-seed`.
"""

VIDEOS = {
    'bw_squat': [
        ('en', 'gsNoPYwWXeM', 'Fix Your Squat (In Just 3-Minutes)', 'Calisthenicmovement'),
        ('it', 'gsNoPYwWXeM', 'Fix Your Squat (In Just 3-Minutes)', 'Calisthenicmovement'),
    ],
    'push_up': [
        ('en', 'IODxDxX7oi4', 'The Perfect Push Up | Do it right!', 'Calisthenicmovement'),
        ('it', 'IODxDxX7oi4', 'The Perfect Push Up | Do it right!', 'Calisthenicmovement'),
    ],
    'incline_push_up': [
        ('en', 'cfns5VDVVvk', 'How To Do An Incline Push Up', 'Train With Adby - Personal Training Gym'),
        ('it', 'LPsnUNupZD4', 'Piegamenti inclinati (pushups con mani su rialzo o al muro)', 'GianxFit'),
    ],
    'lunge': [
        ('en', '3XDriUn0udo', 'The ONLY Way You Should Be Doing Lunges! (Build GREAT Legs)', 'Mind Pump TV'),
        ('it', 'zvaJ9MdWzdM', 'Affondi e glutei: facciamoli correttamente', 'Project inVictus'),
    ],
    'split_squat': [
        ('en', 'la0pLPq-3A8', 'How to do the perfect SPLIT SQUAT: technique and common mistakes', 'Get Exercise Confident'),
        ('it', '9CLqu8fDG9w', 'Come eseguire uno Split Squat', 'Lorenzo Serra - Fitness e Allenamento'),
    ],
    'glute_bridge': [
        ('en', 'wPM8icPu6H8', 'How To Do A Glute Bridge | The Right Way | Well+Good', 'Well+Good'),
        ('it', '6Ee51lGlQFE', 'Tutorial BRIDGE (Ponte Glutei)🍑💪🏻', 'Carmine Menna'),
    ],
    'single_leg_bridge': [
        ('en', '_K_di6h2-Wg', 'How to do a Single-Leg Glute Bridge | The Right Way | Well+Good', 'Well+Good'),
        ('it', 'enixAOktUH4', 'Ponte per i GLUTEI: se lo esegui così è INUTILE!', 'Marcello Chiapponi '),
    ],
    'plank': [
        ('en', 'ASdvN_XEl_c', 'Planks for Beginners | Bowflex®', 'BowFlex'),
        ('it', 'Is-7PPaBcsM', 'Plank: esecuzione corretta', 'Project inVictus'),
    ],
    'side_plank': [
        ('en', 'NXr4Fw8q60o', 'How to Do a Side Plank | Ab Workout', 'Howcast'),
        ('it', '2y5DeaQVeOY', 'Plank laterale. Esecuzione e tecnica.', 'Invictus Club Torino'),
    ],
    'bird_dog': [
        ('en', 'xEDnlOxeJH4', 'How to Do the Bird Dog Exercise: A Guide from Physical Therapists', 'Hinge Health'),
        ('it', 'QQ0Sn3Afaa8', 'Bird dog', 'Lorenzo Serra - Fitness e Allenamento'),
    ],
    'superman': [
        ('en', 'ATly_pW0i6g', 'How to do a Superman | The Right Way | Well+Good', 'Well+Good'),
        ('it', 'z6PJMT2y8GQ', 'Exercise Tutorial - Superman', 'XHIT Daily'),
    ],
    'crunch': [
        ('en', 'MKmrqcoCZ-M', 'How to Do a Stomach Crunch Properly | Gym Workout', 'Howcast'),
        ('it', 'pe24qldX2Y4', 'Crunch Tutorial - Come Fare Gli Addominali - Esercizi Addominali Ed Errori', 'Fixfit - Fitness Lifestyle'),
    ],
    'mountain_climber': [
        ('en', 'cnyTQDSE884', 'How to Do Mountain Climbers | The Right Way | Well+Good', 'Well+Good'),
        ('it', 'cnyTQDSE884', 'How to Do Mountain Climbers | The Right Way | Well+Good', 'Well+Good'),
    ],
    'jumping_jack': [
        ('en', 'nGaXj3kkmrU', 'How to Do Jumping Jacks Properly [Exercise At Home]', 'Babylon'),
        ('it', 'XBtXGqPUy6c', 'Jumping Jack: Esecuzione corretta  || DAVIDE DI COLA PT', 'Davide Di Cola'),
    ],
    'burpee': [
        ('en', 'qLBImHhCXSw', 'How To Do A Burpee | The Right Way | Well+Good', 'Well+Good'),
        ('it', 'qLBImHhCXSw', 'How To Do A Burpee | The Right Way | Well+Good', 'Well+Good'),
    ],
    'inverted_row': [
        ('en', 'GdyhjXlxE-U', 'How To PROPERLY Inverted Row For Muscle Gain', 'Colossus Fitness'),
        ('it', 'PyqMPH_9nUE', 'Remata inversa con tavolo', 'Lorenzo Serra - Fitness e Allenamento'),
    ],
    'step_up': [
        ('en', 'WCFCdxzFBa4', 'How to do the STEP UP: technique and common mistakes', 'Get Exercise Confident'),
        ('it', '6O0z-iLxwC4', 'Step up per i glutei: esecuzione corretta ed errori comuni', 'Project inVictus'),
    ],
    'pike_push_up': [
        ('en', 'lIZ_C4VJnmc', 'How to Master the Pike Pushup (Tutorial + Progressions)', 'Chris Calisthenics'),
        ('it', 'O-IDfFbXewA', 'Allenare le spalle a corpo libero - V PUSH UP', 'Project inVictus'),
    ],
    'dips': [
        ('en', '2z8JmcrW-As', 'The Perfect Dip  - Do it right', 'Calisthenicmovement'),
        ('it', 'IBHDhk6QmBQ', 'Dip (Parallele) Tutorial ed esecuzione', 'Project inVictus'),
    ],
    'calf_raise_bw': [
        ('en', 'CtyIVeJH6lI', "You're Doing Calf Raises WRONG | The Correct Way Taught By Physical Therapist", 'Rehab and Revive'),
        ('it', 'TSWcyXFxdvo', 'Tutorial Calf in piedi', 'Dieta Flessibile'),
    ],
    'pull_up': [
        ('en', 'eGo4IYlbE5g', 'The Perfect Pull Up  - Do it right!', 'Calisthenicmovement'),
        ('it', 'eGo4IYlbE5g', 'The Perfect Pull Up  - Do it right!', 'Calisthenicmovement'),
    ],
    'goblet_squat': [
        ('en', 'MeIiIdhvXT4', 'How To: Goblet Squat', 'ScottHermanFitness'),
        ('it', 'jnm_rsBb1Gc', 'Goblet squat. Esecuzione e tecnica', 'Invictus Club Torino'),
    ],
    'db_row': [
        ('en', 'roCP6wCXPqo', "How to Perfect Your Dumbbell Row | Form Check | Men's Health", "Men's Health"),
        ('it', '-ebafKeAmXs', 'Rematore con manubrio: come eseguirlo correttamente', 'Project inVictus'),
    ],
    'db_shoulder_press': [
        ('en', '0JfYxMRsUCQ', 'Dumbbell Shoulder Press | Exercise Guide', 'Bodybuilding.com'),
        ('it', 'AfIJ6VwYR5g', 'Lento avanti manubri: come farlo correttamente', 'Project inVictus'),
    ],
    'db_bench': [
        ('en', 'IP4oeKh1Sd4', 'How to do the INCLINE DUMBBELL BENCH PRESS! | 2 Minute Tutorial', 'Max Euceda'),
        ('it', 'n8CskqpOPek', 'Panca piana manubri: 4 accorgimenti tenici da fare', 'Project inVictus'),
    ],
    'db_curl': [
        ('en', 'ykJmrZ5v0Oo', 'How to Do a Dumbbell Biceps Curl | Arm Workout', 'Howcast'),
        ('it', '1Qp04kK-k6U', 'Curl 2 manubri in Piedi Tutorial | Esercizio Bicipiti', 'Umberto Miletto'),
    ],
    'hammer_curl': [
        ('en', 'EdWCF9-ZAJI', 'How to Do a Hammer Curl | Female Bodybuilding', 'Howcast'),
        ('it', 'yr9Qu1pcwgM', 'Il curl a martello (hammer) con manubri per i bicipiti', 'Project inVictus'),
    ],
    'lateral_raise': [
        ('en', 'PzsMitRdI_8', 'How to do the DUMBBELL LATERAL RAISE! | 2 Minute Tutorial', 'Max Euceda'),
        ('it', '5Dyh1z6E6rM', 'Alzate laterali con manubri', 'NonSoloFitness'),
    ],
    'db_skullcrusher': [
        ('en', 'ir5PsbniVSc', 'How To: Dumbbell Skull Crusher', 'ScottHermanFitness'),
        ('it', 'moh_O_hHMFs', 'French press manubrio e bilanciere: cosa devi sapere', 'Project inVictus'),
    ],
    'db_split_squat': [
        ('en', 'm8mQ_92_Ylg', 'Fix your form: split squats', 'Jack Hanrahan Fitness '),
        ('it', '9CLqu8fDG9w', 'Come eseguire uno Split Squat', 'Lorenzo Serra - Fitness e Allenamento'),
    ],
    'db_rdl': [
        ('en', '84hrdsHgDuQ', 'How To Do A Single Leg Deadlift | The Right Way | Well+Good', 'Well+Good'),
        ('it', 'DAEXwfd_lZU', 'STACCO MONOPODALICO', 'Matteo Arbelti Trainer'),
    ],
    'russian_twist': [
        ('en', 'wkD8rjkodUI', 'How to Do a Russian Twist | Ab Workout', 'Howcast'),
        ('it', '7r0YerH6Kho', 'Russian Twist - NicoMincuzzi.it', 'Nico in Movimento'),
    ],
    'db_calf_raise': [
        ('en', 'hPA98_r-6e4', 'Standing DB Calf Raises (Exercise Library)', 'Horton Barbell'),
        ('it', '-M4-G8p8fmc', 'How to Do a Calf Raise | Sexy Legs Workout', 'Howcast'),
    ],
    'kb_swing': [
        ('en', 'sSESeQAir2M', 'How To Do A Kettlebell Swing | The Right Way | Well+Good', 'Well+Good'),
        ('it', 'PuAu1FeLcnQ', 'Come eseguire lo Swing con il Kettlebell', 'Umberto Miletto'),
    ],
    'back_squat': [
        ('en', 'Dy28eq2PjcM', 'How to Perform the Squat - Proper Squats Form & Technique', 'Buff Dudes'),
        ('it', 'H1_YLMIkoCU', 'Squat: come eseguirlo correttamente? Tutorial ed esecuzione squat', 'Project inVictus'),
    ],
    'leg_press': [
        ('en', '8EMbB0tCn7Q', 'HOW TO: Seated Leg Press', 'Goodlife Health Clubs'),
        ('it', 'LMTyPl_oo38', 'Leg press: tutorial, esecuzione corretta e varianti comuni', 'Project inVictus'),
    ],
    'bench_press': [
        ('en', 'gRVjAtPip0Y', 'How to Perform Bench Press - Tutorial & Proper Form', 'Buff Dudes'),
        ('it', 'nclAIgM4NJE', 'PANCA PIANA: impariamo a farla bene', 'Project inVictus'),
    ],
    'deadlift': [
        ('en', 'r4MzxtBKyNE', "How To Perfect Your Deadlift | Form Check | Men's Health", "Men's Health"),
        ('it', 'xPs2VFWDWTI', 'Tutorial  Stacco da terra (esecuzione)', 'Project inVictus'),
    ],
    'romanian_deadlift': [
        ('en', '_oyxCn2iSjU', 'HOW TO DO ROMANIAN DEADLIFTS (RDLs): Build Beefy Hamstrings With Perfect Technique', 'Jeff Nippard'),
        ('it', '_ml0wRUcIRE', "Tutorial breve sull'RDL (lo stacco rumeno)", 'Project inVictus'),
    ],
    'hip_thrust': [
        ('en', 'xDmFkJxPzeM', 'How To Build Great Glutes with Perfect Hip Thrust Technique (Fix Mistakes!)', 'Jeff Nippard'),
        ('it', 'IHk9Qn8ttX8', "Hip thrust: guida completa e tutorial eseguire l'hip thrust per i glutei", 'Project inVictus'),
    ],
    'barbell_row': [
        ('en', 'FWJR5Ve8bnQ', 'How to do the BENT-OVER BARBELL ROW! | 2 Minute Tutorial', 'Max Euceda'),
        ('it', 'ELjIQ5KHpJE', 'Rematore con il Bilanciere BodyBuilding | Tutorial 1 minuto', 'Umberto Miletto'),
    ],
    'cable_row': [
        ('en', 'xQNrFHEMhI4', 'Seated Cable Row | Exercise Guide', 'Bodybuilding.com'),
        ('it', 'qaR7MJw1AOY', 'Pulley basso ed allenamento della schiena', 'Project inVictus'),
    ],
    'lat_pulldown': [
        ('en', 'SALxEARiMkw', 'How to do Lat Pulldowns (AVOID MISTAKES!)', 'ATHLEAN-X™'),
        ('it', 'NL6Lqd6nU-g', "Lat machine: tutto quello che c'è da sapere", 'Project inVictus'),
    ],
    'overhead_press': [
        ('en', 'F3QY5vMz_6I', 'How to Perform Overhead Press - Proper Technique & Form', 'Buff Dudes'),
        ('it', '8yVU8Oe_WlA', 'Military press: come lo esegue il selezionatore della nazionale di powerlifting', 'Project inVictus'),
    ],
    'leg_curl': [
        ('en', 'jxctD6fL_FQ', 'Lying Leg Curls - Leg Exercise - Bodybuilding.com', 'Bodybuilding.com'),
        ('it', '1zevKZn_n1E', 'Leg curl: come si esegue correttamente? Tutorial ed esecuzione', 'Project inVictus'),
    ],
    'leg_extension': [
        ('en', 'ljO4jkwv8wQ', 'How To Do Leg Extensions With Perfect Technique (Grow Every Quad Head)', 'Jeff Nippard'),
        ('it', 'wRSr98kKUsg', "Leg extension: tutto quello che c'è da sapere", 'Project inVictus'),
    ],
    'triceps_pushdown': [
        ('en', '8WL0m0vLAPo', 'How to Do Triceps Push Downs', 'LIVESTRONG'),
        ('it', 'z-GYsUm3f9c', 'Push Down tricipiti: come eseguirlo correttamente', 'Project inVictus'),
    ],
    'barbell_curl': [
        ('en', 'kwG2ipFRgfo', 'How to Do a Barbell Curl | Arm Workout', 'Howcast'),
        ('it', '9U_Um9aE2I8', 'Curl bilanciere: massima tensione sul bicipite', 'Project inVictus'),
    ],
    'calf_raise_gym': [
        ('en', 'SVtg-1loH4c', 'How to PROPERLY Standing Calf Raise | Tips & Common Mistakes', 'Colossus Fitness'),
        ('it', '9HbbuUPsdPw', '[Tutorial] Calf machine in piedi', 'CORSI EVENTI 4 SPORT'),
    ],
    'face_pull': [
        ('en', 'ljgqer1ZpXg', 'STOP F*cking Up Face Pulls (PROPER FORM!)', 'ATHLEAN-X™'),
        ('it', 'ljgqer1ZpXg', 'STOP F*cking Up Face Pulls (PROPER FORM!)', 'ATHLEAN-X™'),
    ],
}
