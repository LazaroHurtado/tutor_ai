.PHONY: backend

backend:
	@CONFIG_YAML=./config.yml exec uvicorn app.main:app --reload-dir app $(ARGS)

