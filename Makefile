TF := terraform

TF_MARIADB := $(TF) -chdir=terraform/mariadb
TF_GRAFANA := $(TF) -chdir=terraform/grafana

.PHONY: \
	init fmt validate plan apply destroy


# ----------------------------------------
# All components
# ----------------------------------------

init:
	$(MAKE) mariadb-init
	$(MAKE) grafana-init

fmt: 
	$(MAKE) mariadb-fmt
	$(MAKE) grafana-fmt

validate: 
	$(MAKE) mariadb-validate
	$(MAKE) grafana-validate

plan:
	$(MAKE) mariadb-plan
	$(MAKE) grafana-plan

apply:
	$(MAKE) mariadb-apply
	$(MAKE) grafana-apply

destroy:
	$(MAKE) grafana-destroy
	$(MAKE) mariadb-destroy


# ----------------------------------------
# Component pattern rules
# ----------------------------------------

mariadb-%:
	$(TF_MARIADB) $*

grafana-%:
	$(TF_GRAFANA) $*
