#!/bin/bash
cd ~/projects/my-reserve
az acr login --name myreserveacr
docker build -f Dockerfile.prod -t myreserveacr.azurecr.io/my-reserve:latest .
docker push myreserveacr.azurecr.io/my-reserve:latest
az webapp restart --resource-group rg-my-reserve --name my-reserve-app
