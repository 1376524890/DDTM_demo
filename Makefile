SHELL := /bin/bash
export TMPDIR := $(CURDIR)/.work/tmp

.PHONY: prepare-workdir setup-zkp prepare-mnist test-python test-zkp test-contracts test-gateway test-v1 test-all up down logs smoke dispute-smoke

prepare-workdir:
	mkdir -p "$(TMPDIR)" .work/pytest .work/valor-worker .work/onchain-smoke

setup-zkp: prepare-workdir
	cd ddtm_zkp && mkdir -p bin artifacts/v1 ../ddtm_evm/contracts/generated && \
		go build -o bin/v1setup ./cmd/v1setup && \
		./bin/v1setup --artifacts artifacts/v1 --contracts ../ddtm_evm/contracts/generated && \
		go build -o bin/v1prove ./cmd/v1prove

prepare-mnist: prepare-workdir
	python scripts/download_mnist.py

test-python: prepare-mnist
	python -m pytest -q

test-zkp: prepare-workdir
	cd ddtm_zkp && go test ./v1/... ./cmd/v1setup ./cmd/v1prove ./cmd/v1prover

test-contracts: setup-zkp
	cd ddtm_evm && npm install --no-audit --no-fund && \
		DDTM_V1_REAL_ZKP=1 DDTM_V1_PROVER_BIN=../ddtm_zkp/bin/v1prove \
		DDTM_V1_ZKP_ARTIFACTS=../ddtm_zkp/artifacts/v1 npx hardhat test test/real_zkp_test.js

test-gateway: prepare-workdir
	cd services/gateway && npm install --no-audit --no-fund && npm test

test-v1: test-zkp test-contracts test-gateway

test-all: test-python test-v1

up:
	docker compose up --build -d

down:
	docker compose down

logs:
	docker compose logs -f --tail=200

smoke:
	bash scripts/onchain/v1_smoke.sh

dispute-smoke:
	bash scripts/onchain/v1_dispute_smoke.sh
