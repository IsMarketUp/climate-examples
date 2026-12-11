#!/bin/sh
# Downloads the full history as climate-history.csv
curl -sS -o climate-history.csv https://ismarketup.com/api/climate/history.csv
head -n 5 climate-history.csv
