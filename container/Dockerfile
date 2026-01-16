# syntax=docker/dockerfile:1
FROM europe-docker.pkg.dev/edo-ds-train-me-lab/edo-ds-docker-release/edo-ds-ml-docker-python-gar-311:v1.0.0

RUN --mount=type=secret,id=google_application_credentials_file \
	export GOOGLE_APPLICATION_CREDENTIALS=/run/secrets/google_application_credentials_file && \
	pip install --user --upgrade pip

WORKDIR /model

COPY requirements.txt .
RUN --mount=type=secret,id=google_application_credentials_file \
	export GOOGLE_APPLICATION_CREDENTIALS=/run/secrets/google_application_credentials_file && \
	pip install --no-cache-dir -r requirements.txt

COPY MANIFEST.in .
COPY README.md .
COPY pyproject.toml .
COPY setup.cfg .
COPY src/ src/

RUN --mount=type=secret,id=google_application_credentials_file \
	export GOOGLE_APPLICATION_CREDENTIALS=/run/secrets/google_application_credentials_file && \
	pip install --no-cache-dir .


