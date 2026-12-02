.PHONY: setup new-proposal new-paper check council cite

setup:
	python3 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt

new-proposal:
	@test -n "$(NAME)" || (echo "NAME=<이름> 필요" && exit 1)
	@test ! -e proposals/$(NAME) || (echo "이미 존재: proposals/$(NAME)" && exit 1)
	cp -r proposals/_template proposals/$(NAME) && echo "created proposals/$(NAME)"

new-paper:
	@test -n "$(NAME)" || (echo "NAME=<이름> 필요" && exit 1)
	@test ! -e papers/$(NAME) || (echo "이미 존재: papers/$(NAME)" && exit 1)
	cp -r papers/_template papers/$(NAME) && echo "created papers/$(NAME)"

check:
	@test -n "$(PROPOSAL)" || (echo "PROPOSAL=<이름> 필요" && exit 1)
	python3 scripts/check_proposal.py proposals/$(PROPOSAL)

council:
	@test -n "$(FILE)" || (echo "FILE=<초안 경로> 필요" && exit 1)
	python3 scripts/council.py $(FILE) --rubric $(or $(RUBRIC),prompts/council/reviewer_generic.md)

cite:
	@test -n "$(BIB)" || (echo "BIB=<bib 경로> 필요" && exit 1)
	python3 scripts/verify_citations.py $(BIB)
