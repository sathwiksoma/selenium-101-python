FROM mcr.microsoft.com/devcontainers/base:ubuntu-24.04

# Install Python and required packages
RUN apt-get update && export DEBIAN_FRONTEND=noninteractive \
    && apt-get -y install --no-install-recommends python3 python3-pip python3-venv python3-full \
    && apt-get clean && rm -rf /var/lib/apt/lists/*

# Create a symlink for python command
RUN ln -s /usr/bin/python3 /usr/bin/python

# Set up workspace
WORKDIR /workspaces/Test

# Create a script to set up the environment
RUN echo '#!/bin/bash\n\
if [ ! -d "venv" ]; then\n\
    echo "Creating virtual environment..."\n\
    python3 -m venv venv\n\
    echo "Installing dependencies..."\n\
    ./venv/bin/pip install --upgrade pip\n\
    ./venv/bin/pip install -r requirements.txt\n\
    echo "✅ Environment setup complete!"\n\
else\n\
    echo "✅ Virtual environment already exists"\n\
fi' > /usr/local/bin/setup-env.sh && chmod +x /usr/local/bin/setup-env.sh
