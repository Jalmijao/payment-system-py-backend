run api locally
uvicorn main:app --reload


run database local

docker build -t local-mysql .
docker run --name mysql-local -p 3306:3306 -d local-mysql