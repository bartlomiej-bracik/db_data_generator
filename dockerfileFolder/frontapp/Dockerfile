From node:24-alpine AS builder


WORKDIR /frontapp/web_page/

COPY web_page/package.json web_page/package-lock.json* ./
     

RUN --mount=type=cache,target=/root/.npm npm ci

COPY . .

RUN npm run build

##########
FROM docker.io/library/nginx:latest AS runner

COPY --chown=nginx:nginx --from=builder /frontapp/web_page/dist /usr/share/nginx/html

USER nginx

EXPOSE 8010

ENTRYPOINT ["nginx", "-c", "/etc/nginx/nginx.conf"]
CMD ["-g", "daemon off;"]