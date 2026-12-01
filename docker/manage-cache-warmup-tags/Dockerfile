FROM public.ecr.aws/lambda/python:3.15@sha256:37b8f6022de71e3a0484d30fa46fad031ea838106fa126b694e2b4f87e491d6e

COPY scheduled-tasks/requirements.txt ${LAMBDA_TASK_ROOT}/requirements.txt
RUN pip install --no-cache-dir -r "${LAMBDA_TASK_ROOT}/requirements.txt"

COPY scheduled-tasks/configuration.py manage-cache-warmup-tags/app.py ${LAMBDA_TASK_ROOT}/

CMD ["app.handler"]
