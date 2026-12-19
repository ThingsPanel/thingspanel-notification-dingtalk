# ThingsPanel notification plugin: DingTalk group robot

DingTalk custom group robot only. Target and signing secret are instance configuration; no delivery receipt is claimed.

This is an independent Go module for the frozen ThingsPanel notification plugin HTTP v1 contract. It includes the provider adapter, executable, tests, and a source snapshot of the portable SDK so it builds without Encore/Core imports or external Go dependencies. SDK source is maintained at [thingspanel-notification-plugin-sdk](https://github.com/ThingsPanel/thingspanel-notification-plugin-sdk); compare snapshots when upgrading.

## Build and test

```sh
GOPROXY=off GOSUMDB=off go test ./...
GOPROXY=off GOSUMDB=off go vet ./...
GOPROXY=off GOSUMDB=off go build ./cmd/plugin
```

Tests use local fixtures only. Running the executable does not authorize or perform a real provider send. Do not put credentials in source control or logs. `accepted` means provider submission acceptance, not delivery; uncertain outcomes are not automatically retried.

The module path is `github.com/ThingsPanel/thingspanel-notification-dingtalk`. This project is licensed under Apache-2.0.

## 钉钉群机器人

用于 ThingsPanel 社区版通知中心。每个通知账号对应一个钉钉自定义群机器人，支持加签文本消息。应用内机器人和单聊不在此插件范围内。

1. 超管在资源中心的消息通知分类安装钉钉群机器人，随后在本地插件中为指定租户开通权限。
2. 超管为该租户创建账号，填写群机器人 Webhook 和加签密钥。账号名称建议包含项目和群名。
3. 租户管理员在通知策略中选中该账号。目标固定为所绑定的群，无需填写成员 ID。测试发送会真实投递，请先核对目标群。

### 安装包

[GitHub Releases](https://github.com/ThingsPanel/thingspanel-notification-dingtalk/releases) 提供按系统架构区分的签名包。目录镜像位于 [ThingsPanel 资源中心](https://r.thingspanel.cn/)。每个 ZIP 包含 dingtalk、release.json 和 release.sig。安装器使用预置的发布公钥验证清单签名、平台、版本和程序摘要。仅支持带通知安装服务的 ThingsPanel 版本。

### 独立运行

服务读取 NOTIFICATION_PLUGIN_TOKEN 和可选的 NOTIFICATION_PLUGIN_LISTEN，默认仅监听 127.0.0.1:5003。服务令牌与机器人密钥分别保管。服务本身使用 HTTP，跨主机连接需通过受信 TLS 代理。不要将机器人密钥写入安装包或日志。

Send success means the provider accepted the request. Administrators grant tenant access separately from installation. The signed ZIP contains the executable and its release metadata, without any user credentials.
