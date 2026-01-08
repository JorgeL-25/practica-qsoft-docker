FROM alpine:3.20

RUN apk add --no-cache curl

WORKDIR /client
COPY run.sh .
RUN chmod +x run.sh

ENV API_URL="http://api:5000"

CMD ["./run.sh"]
