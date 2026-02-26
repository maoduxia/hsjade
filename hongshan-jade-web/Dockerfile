# 使用 Nginx 作为静态文件服务器
FROM nginx:alpine

# 复制前端文件
COPY hongshan-jade-web/public /usr/share/nginx/html

# 复制 Nginx 配置
COPY nginx.conf /etc/nginx/conf.d/default.conf

# 暴露端口
EXPOSE 80

# 启动 Nginx
CMD ["nginx", "-g", "daemon off;"]
