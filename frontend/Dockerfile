FROM nginx:1.23-alpine

# Remove default nginx config
RUN rm /etc/nginx/conf.d/default.conf

# Copy custom nginx config
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Copy static frontend files
COPY index.html /usr/share/nginx/html/index.html
COPY expo.html /usr/share/nginx/html/expo.html
COPY store.html /usr/share/nginx/html/store.html

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
