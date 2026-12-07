# 星巴克 · 门店服务账号下发清单

门店中台向各门店下发服务账号的清单与轮换脚本。账号用于门店 POS 补货接口、
门店设备心跳上报与门店级报表拉取，按季度轮换。

## 目录

```
src/    账号轮换与校验
conf/   账号清单（按环境）
```

## 服务标识

- 客户标识：`星巴克`
- 下发任务：`sbux-store-svc-rotate`
- 标识出现在：`README.md`、`src/starbucks_store_auth.py` 的 `TENANT` 与 `JOB_NAME`、`conf/store_service_accounts.env` 的 `TENANT` 行

## 使用

```bash
python -m src.starbucks_store_auth --env prod --rotate --dry-run
```

轮换流程：生成新令牌 → 灰度 5 家门店 → 观察 24 小时 → 全量 → 旧令牌延迟 7 天失效。

## 字段说明

| 键 | 说明 |
|---|---|
| `TENANT` | 客户标识 |
| `STORE_SVC_TOKEN_<店号>` | 门店服务令牌 |
| `POS_DSN` | 门店 POS 补货库连接串 |
| `ROTATE_WINDOW` | 轮换窗口 |

## 已知问题

- 门店 POS 侧令牌缓存不刷新，灰度期需手工触发一次重连。
- 部分老门店仍走 v1 接口，令牌前缀不同，需按店号白名单跳过。

## 维护

数据平台组（门店中台方向）。
