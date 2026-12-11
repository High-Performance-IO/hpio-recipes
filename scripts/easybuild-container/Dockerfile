FROM ubuntu:24.04

RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
    bzip2 ca-certificates curl file gawk git libibverbs-dev libssl-dev lmod make \
    openssh-client patch perl pkg-config python3 python3-venv rdma-core unzip wget xz-utils \
    build-essential less nano

RUN python3 -m venv /opt/eb && /opt/eb/bin/pip install --no-cache-dir \
    easybuild==5.4.2 GitPython keyring keyrings.alt pycodestyle

ENV PATH=/opt/eb/bin:/usr/share/lmod/lmod/libexec:$PATH \
    LMOD_CMD=/usr/share/lmod/lmod/libexec/lmod \
    EB_PYTHON=/opt/eb/bin/python \
    HOME=/home/eb \
    EASYBUILD_PREFIX=/home/eb/easybuild \
    PYTHON_KEYRING_BACKEND=keyrings.alt.file.PlaintextKeyring

WORKDIR /home/eb
CMD ["bash"]
