# Multi-stage build for minimal image size
FROM golang:1.23-alpine AS builder

WORKDIR /app

# Copy only the files needed for dependency resolution
COPY main.go ./
COPY resources ./resources

# Initialize Go module and fetch dependencies
RUN go mod init mcp-flutter-senior && \
    go get github.com/mark3labs/mcp-go@v0.8.2 && \
    go mod tidy

# Build the binary with optimizations
RUN CGO_ENABLED=0 GOOS=linux go build -ldflags="-s -w" -o mcp-server main.go

# Final stage - minimal image
FROM alpine:latest

WORKDIR /app

# Copy the binary and resources from the builder stage
COPY --from=builder /app/mcp-server .
COPY --from=builder /app/resources ./resources

# Expose the port (though MCP usually uses stdio)
EXPOSE 8080

# Run the server
ENTRYPOINT ["./mcp-server"]
