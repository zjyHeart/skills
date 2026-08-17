---
title: "{{title}}"
tags:
  - source-analysis
source_repo: "{{repository_url}}"
source_commit: "{{commit_sha}}"
status: complete
---

# {{title}}

## 这章回答什么

{{question}}

## 结论先行

{{summary}}

## 真实调用路径

{{call_path}}

## 状态与数据契约

{{state_contracts}}

## 失败、取消与持久化

{{failure_paths}}

## 测试证据

{{test_evidence}}

## 证据分层

> [!source] 源码事实
> {{source_facts}}

> [!note] 推断
> {{inference}}

> [!warning] 未确认
> {{unknowns}}

## 相关笔记

- [[{{moc_title}}]]
- [[{{source_index}}]]
