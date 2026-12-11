# wger + the Pineapple coach, for the Pineapple Hub on a Raspberry Pi (arm64) or any amd64 machine.
# Built from the official image of the same release this branch starts from (tag 2.7), so the code matches.
ARG WGER_IMAGE=wger/server:2.7.0
FROM ${WGER_IMAGE}

ENV DJANGO_SETTINGS_MODULE=settings.pineapple

COPY --chown=wger:wger settings/pineapple.py /home/wger/src/settings/pineapple.py
COPY --chown=wger:wger wger/coach /home/wger/src/wger/coach
COPY --chown=wger:wger wger/core/templates/navigation.html /home/wger/src/wger/core/templates/navigation.html
COPY --chown=wger:wger extras/pineapple/entrypoint.sh /home/wger/pineapple-entrypoint.sh

RUN cd /home/wger/src/wger/coach && env -u DJANGO_SETTINGS_MODULE django-admin compilemessages

CMD ["/bin/bash", "/home/wger/pineapple-entrypoint.sh"]
