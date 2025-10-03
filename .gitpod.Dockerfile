# Gitpod Dockerfile for legacy Gitpod Classic
# Note: Modern Gitpod uses .devcontainer/Dockerfile
# This file is provided for compatibility with older Gitpod Classic environments

FROM gitpod/workspace-python-3.12

# Install required packages for virtual environments
RUN sudo apt-get update && sudo apt-get install -y python3-venv python3-full

# Set up environment
USER gitpod

# Create workspace directory structure
RUN mkdir -p /workspace/Test

WORKDIR /workspace/Test