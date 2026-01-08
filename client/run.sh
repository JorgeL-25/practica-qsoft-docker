#!/bin/sh
set -e

echo "Cliente: llamando a la API..."
echo "-> /hello"
curl -s "${API_URL}/hello"
echo

echo "-> /time"
curl -s "${API_URL}/time"
echo
