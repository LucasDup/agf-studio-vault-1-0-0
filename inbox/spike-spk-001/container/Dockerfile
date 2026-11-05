FROM node:22-bookworm
RUN apt-get update && apt-get install -y --no-install-recommends git python3 python3-pip ca-certificates && rm -rf /var/lib/apt/lists/* \
 && pip3 install --break-system-packages uv \
 && npm install -g @github/copilot@1.0.102
RUN useradd -m -u 10001 agent
USER agent
WORKDIR /work
ENV HOME=/home/agent
