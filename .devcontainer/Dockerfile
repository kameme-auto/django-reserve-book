FROM python:3.12-bookworm

# 日本語ロケール設定
RUN apt-get update && apt-get install -y locales \
    && sed -i 's/# ja_JP.UTF-8/ja_JP.UTF-8/' /etc/locale.gen \
    && locale-gen \
    && apt-get clean && rm -rf /var/lib/apt/lists/*

ENV LANG=ja_JP.UTF-8
ENV LANGUAGE=ja_JP:ja

# Azure CLI をインストール
RUN curl -sL https://aka.ms/InstallAzureCLIDeb | bash

# Node.js をインストール（Claude Code CLI に必要）
RUN curl -fsSL https://deb.nodesource.com/setup_24.x | bash - \
    && apt-get install -y nodejs

# Claude Code CLI をインストール
RUN npm install -g @anthropic-ai/claude-code

# 作業ディレクトリ
WORKDIR /workspace
