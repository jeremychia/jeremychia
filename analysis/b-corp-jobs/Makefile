.PHONY: companies jobs all

RUN := uv run --with requests python

companies:
	$(RUN) scripts/companies.py $(if $(REFRESH),--refresh,)

jobs:
	$(RUN) scripts/jobs.py

all: companies jobs
