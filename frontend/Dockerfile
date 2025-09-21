# Frontend Dockerfile
FROM node:20-alpine as build
WORKDIR /app
COPY package.json .
COPY tsconfig.json .
COPY vite.config.ts .
COPY tailwind.config.cjs .
COPY postcss.config.cjs .
COPY index.html .
COPY src ./src
ARG VITE_API_BASE_URL
ENV VITE_API_BASE_URL=${VITE_API_BASE_URL}
RUN npm ci || npm i
RUN npm run build

FROM nginx:stable-alpine
COPY --from=build /app/dist /usr/share/nginx/html
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
