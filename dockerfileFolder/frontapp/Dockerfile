From dhi.io/node:24-alpine3.22-dev AS builder


WORKDIR /frontapp

COPY package.json package-lock.json* ./
     

RUN --mount=type=cache,target=/root/.npm npm ci

COPY . .

RUN npm run build

##########
FROM docker.io/library/nginx:latest AS runner

COPY --chown=nginx:nginx --from=builder /frontapp/dist /usr/share/nginx/html

USER nginx

EXPOSE 8010

ENTRYPOINT ["nginx", "-c", "/etc/nginx/nginx.conf"]
CMD ["-g", "daemon off;"]