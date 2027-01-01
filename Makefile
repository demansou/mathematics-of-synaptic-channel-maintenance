.PHONY: synthetic check proofs
synthetic:
	cd synthetic && python sampling.py
check:
	cd synthetic && python -m unittest -v
	python -m unittest discover -s tests -v
proofs:
	cd lean && lake build && lake env lean Audit.lean

.PHONY: verify
verify: check proofs
