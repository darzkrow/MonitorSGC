# Dockerfile for the frontend (React + Vite)

# Use a Node.js base image
FROM node:18-alpine

# Set working directory
WORKDIR /app

# Copy package.json and package-lock.json
COPY package.json ./
COPY package-lock.json* ./

# Install dependencies
RUN npm install

# Copy the rest of the application code
COPY . .

# Expose the port for the development server
EXPOSE 5173

# The command to start the development server is in docker-compose.yml
