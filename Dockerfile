# Stage 1: Builder
FROM golang:1.23-alpine AS builder

# Install CA certificates and UPX
RUN apk add --no-cache ca-certificates upx

WORKDIR /app

# Module Cache Optimization
COPY go.mod* go.sum* ./
RUN if [ -f go.mod ]; then \
    go mod download; \
    else \
    go mod init mcp-flutter-senior && \
    go get github.com/mark3labs/mcp-go@v0.8.2 && \
    go mod tidy; \
    fi

COPY . .

# Build with heavy stripping flags
RUN CGO_ENABLED=0 GOOS=linux go build -a -installsuffix cgo \
    -ldflags="-s -w -extldflags '-static'" \
    -o mcp-server main.go

# Extreme compression with UPX
RUN upx -9 mcp-server

# Stage 2: Final (The smallest possible)
FROM scratch

# Copy certificates for external API calls
COPY --from=builder /etc/ssl/certs/ca-certificates.crt /etc/ssl/certs/

WORKDIR /app

# Copy only the binary and required resources
COPY --from=builder /app/mcp-server .
COPY --from=builder /app/resources ./resources

# MCP via stdio doesn't need ports, but kept for monitoring/future
EXPOSE 8080

ENTRYPOINT ["./mcp-server"]
