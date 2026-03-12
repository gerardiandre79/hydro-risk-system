FROM alpine

RUN apk add --no-cache curl

COPY cronjob /etc/crontabs/root

CMD ["crond","-f"]