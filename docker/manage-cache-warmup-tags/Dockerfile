FROM public.ecr.aws/lambda/python:3.13@sha256:e0237850eecd760896365e768bac1526ea01098e325fa590e5bc735b26d5dbb9

COPY scheduled-tasks/requirements.txt ${LAMBDA_TASK_ROOT}/requirements.txt
RUN pip install --no-cache-dir -r "${LAMBDA_TASK_ROOT}/requirements.txt"

COPY scheduled-tasks/configuration.py manage-cache-warmup-tags/app.py ${LAMBDA_TASK_ROOT}/

CMD ["app.handler"]
