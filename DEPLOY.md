# 红山玉器鉴定系统 - Docker 部署指南

## 系统要求

- Windows 10/11、Mac OS、或 Linux
- 内存：4GB+
- 磁盘空间：2GB+

---

## 第一步：安装 Docker

### Windows/Mac 用户

1. 访问 https://www.docker.com/products/docker-desktop
2. 点击 "Download Docker Desktop"
3. 下载完成后双击安装包
4. 按提示完成安装（一直点"下一步"即可）
5. 安装完成后重启电脑
6. 打开 Docker Desktop，等待显示"Docker is running"

### Linux 用户

```bash
# Ubuntu/Debian
curl -fsSL https://get.docker.com | sh
sudo usermod -aG docker $USER
```

---

## 第二步：下载代码

### 方式一：从 GitHub 下载（推荐）

1. 访问：https://github.com/你的用户名/hongshan-jade-id
2. 点击绿色按钮 "Code" → "Download ZIP"
3. 解压到任意文件夹

### 方式二：直接复制

让朋友把代码文件夹直接拷给你

---

## 第三步：启动系统

### Windows 用户

1. 打开解压后的文件夹
2. 在文件夹空白处按住 `Shift` + 右键
3. 选择 "在此处打开 PowerShell 窗口" 或 "打开命令窗口"
4. 输入以下命令：

```powershell
docker-compose up -d
```

5. 等待下载完成（第一次需要几分钟）

### Mac/Linux 用户

1. 打开终端
2. 进入代码文件夹：

```bash
cd /path/to/hongshan-jade-id
```

3. 运行：

```bash
docker-compose up -d
```

---

## 第四步：访问系统

打开浏览器，访问：

```
http://localhost:3000
```

🎉 完成！现在可以使用红山玉器鉴定系统了。

---

## 常用命令

| 命令 | 作用 |
|------|------|
| `docker-compose up -d` | 启动系统 |
| `docker-compose down` | 停止系统 |
| `docker-compose logs` | 查看运行日志 |
| `docker-compose restart` | 重启系统 |

---

## 故障排除

### 问题1：端口被占用

**现象**：提示 "port is already allocated"

**解决**：修改 `docker-compose.yml` 中的端口：
```yaml
ports:
  - "3001:80"  # 把 3000 改成 3001
```

然后访问 `http://localhost:3001`

### 问题2：Docker 启动失败

**现象**：Docker Desktop 打不开

**解决**：
1. 检查是否开启了虚拟化（BIOS 中 Intel VT-x 或 AMD-V）
2. Windows 用户需要开启 WSL2 功能

### 问题3：无法访问

**检查步骤**：
1. 确认 Docker Desktop 正在运行
2. 运行 `docker ps` 查看容器状态
3. 运行 `docker-compose logs` 查看错误信息

---

## 联系支持

如有问题，请联系：
- 邮箱：your-email@example.com
- 微信：your-wechat

---

**版本**：v1.0  
**更新日期**：2026-02-26
