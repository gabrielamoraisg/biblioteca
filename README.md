# Biblioteca

Nome completo: preencher

Matrícula: preencher

GitHub: https://github.com/gabrielamoraisg/biblioteca

Docker Hub: https://hub.docker.com/r/SEU_USUARIO/biblioteca-web

## Executar

```bash
git clone https://github.com/gabrielamoraisg/biblioteca.git
cd biblioteca
cp .env.example .env
docker compose up --build
```

No PowerShell, utilize `Copy-Item .env.example .env` no lugar de `cp`.

API: http://localhost:8000/api/livros/

Leitores: http://localhost:8000/api/leitores/

Empréstimos: http://localhost:8000/api/emprestimos/

Admin: http://localhost:8000/admin/

## Imagem Docker Hub

```bash
docker pull SEU_USUARIO/biblioteca-web:v1
```
