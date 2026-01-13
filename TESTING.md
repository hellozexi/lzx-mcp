# MCP Server 集成测试指南

## 📋 项目已完成

你的 MCP Server 演示项目已经创建完成！现在让我们验证它是否正常工作。

## 🎯 已创建的文件

```
/Users/bytedance/workingspace/lzx-mcp/
├── demo_mcp_server.py              # MCP Server 主程序
├── test_server.py                  # 测试脚本
├── pyproject.toml                  # 项目配置
├── README.md                       # 详细说明文档
├── claude_desktop_config.example.json  # 配置示例
├── .gitignore                      # Git 忽略文件
└── TESTING.md                      # 本测试指南
```

## ✅ 第一步：验证 Server 代码

运行测试脚本，确保工具定义正确：

```bash
uv run test_server.py
```

你应该看到 3 个工具被列出：
- calculate
- get_current_time
- analyze_text

## ✅ 第二步：检查 Claude Code 配置

配置文件已创建在：
```
~/Library/Application Support/Claude/claude_desktop_config.json
```

配置内容：
```json
{
  "mcpServers": {
    "demo-server": {
      "command": "uv",
      "args": [
        "--directory",
        "/Users/bytedance/workingspace/lzx-mcp",
        "run",
        "demo-mcp-server"
      ]
    }
  }
}
```

## ✅ 第三步：重启 Claude Code

**重要**：你必须完全重启 Claude Code 才能加载新的 MCP server：

1. 完全退出 Claude Code（Cmd+Q）
2. 重新启动 Claude Code

## ✅ 第四步：测试 MCP 工具调用

重启后，你可以在 Claude Code 中尝试以下命令来测试 MCP server：

### 测试 1：计算器
```
请帮我计算 123 乘以 456
```

预期输出应该显示：123 × 456 = 56088

### 测试 2：获取时间
```
获取当前的完整时间
```

预期输出应该显示当前日期和时间

### 测试 3：文本分析
```
分析这段文本的统计信息：
Model Context Protocol is an open protocol that enables AI applications to connect with external tools and data sources.
```

预期输出应该显示：
- Word count（字数）
- Character count（字符数）
- Characters (no spaces)（不含空格字符数）
- Line count（行数）
- Average word length（平均字长）

## 🐛 故障排除

### 问题 1：工具没有出现在 Claude Code 中

**解决方案**：
1. 确认配置文件路径正确
2. 确认配置文件格式正确（有效的 JSON）
3. 完全重启 Claude Code（不只是关闭窗口）
4. 检查 Claude Code 日志是否有错误信息

### 问题 2：调用工具时出错

**解决方案**：
1. 在终端中手动测试 server：
   ```bash
   uv run demo-mcp-server
   ```
   如果 server 有错误，会显示在输出中

2. 检查依赖是否正确安装：
   ```bash
   uv pip list | grep mcp
   ```

### 问题 3：uv 命令找不到

**解决方案**：
使用系统 Python 配置（修改配置文件）：

```json
{
  "mcpServers": {
    "demo-server": {
      "command": "demo-mcp-server"
    }
  }
}
```

## 📚 下一步

现在你有一个工作的 MCP server！你可以：

1. **修改现有工具**：编辑 `demo_mcp_server.py` 来修改工具行为
2. **添加新工具**：在 `list_tools()` 中添加新的 Tool 定义
3. **集成真实 API**：例如添加天气、股票、数据库查询等工具
4. **查看日志**：在 Claude Code 的设置中启用 MCP 日志来调试

## 🔍 查看 MCP 日志

在 Claude Code 中启用详细日志：

1. 打开 Claude Code 设置
2. 找到 "MCP" 或 "Advanced" 设置
3. 启用 "Debug mode" 或 "Verbose logging"
4. 重启 Claude Code
5. 查看 Console 或日志文件中的 MCP 通信信息

## 🎓 学习资源

- MCP 协议规范：https://modelcontextprotocol.io/
- MCP Python SDK：https://github.com/modelcontextprotocol/python-sdk
- 其他 MCP Servers 示例：https://github.com/modelcontextprotocol/servers

---

祝你使用愉快！如有问题，可以查看 README.md 或提 Issue。
