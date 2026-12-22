from the alr now then for the program 2 add this as file dude 
(
set -e

mkdir -p program-2/src
cd program-2

cat > src/index.js <<'EOF'
const express = require('express');
const app = express();

app.get('/', (req, res) => {
    res.send('Hello from multi-stage Docker!');
});

app.listen(3000, () => {
    console.log('Server running on port 3000');
});
EOF

cat > package.json <<'EOF'
{
    "name": "program-2",
    "version": "1.0.0",
    "scripts": {
        "start": "node dist/index.js",
        "build": "mkdir -p dist && cp -r src/* dist/"
    },
    "dependencies": {
        "express": "^4.18.2"
    }
}
EOF

cat > Dockerfile <<'EOF'
# Stage 1: Build Stage
FROM node:20-alpine AS builder
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN npm run build

# Stage 2: Production Stage
FROM node:20-alpine
WORKDIR /app
COPY --from=builder /app/package*.json ./
COPY --from=builder /app/dist ./dist
COPY --from=builder /app/node_modules ./node_modules
EXPOSE 3000
CMD ["node", "dist/index.js"]
EOF

cat > .dockerignore <<'EOF'
node_modules
dist
EOF

npm install
docker build -t program-2 .
docker run -it --name container-2 -p 3000:3000 program-2
)

name it pro2 
