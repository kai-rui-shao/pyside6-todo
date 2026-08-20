# Todo待办工具
基于 PySide6 开发的桌面待办小工具

## 关于 EXE 文件
> 非常抱歉，打包生成的exe文件较大，超出GitHub Release单文件25MB的上限，所以本仓库暂不提供编译完成的exe。

## 功能
- 添加、标记待办任务
- 标记完成（灰色删除线）
- 搜索、筛选全部/已完成/未完成
- 右键菜单：切换任务状态、删除任务
- json本地保存任务：程序目录下 `todo.json` 储存所有任务，关闭程序不会丢失
  
## 预览
### 主界面
![主界面](./screenshots/main.png)
### 编辑任务弹窗
![编辑弹窗](./screenshots/edit.png)
### 右键菜单
![右键菜单](./screenshots/rightmenu.png)

## 运行
1. 环境依赖
需要安装 Python 3.8 及以上版本
> 如果你的电脑没有安装 Python，请前往官方网站下载：
> https://www.python.org/downloads/

> 安装时务必勾选 **Add Python to PATH**（添加到系统环境变量），否则pip命令无法使用。
2. 安装依赖
```bash
pip install pyside6 pyinstaller
```
3. 运行源码
```bash
python todo.py
```

## 打包exe
> 参数说明：
> - `-F`：单文件打包，静态链接，不附加dll
> - `-w`：运行时不弹出黑色窗口，调试阶段可去掉 `-w`，方便查看报错
> - `-i todo_icon.ico`：**可选**，设置exe图标，不需要自定义图标可以删掉这一段
```bash
pyinstaller -F -w -i todo_icon.ico todo.py
```
打包完成后，exe 文件会生成在 `dist` 文件夹里

## 项目文件说明
|文件|用途|
|------|------|
|todo.py|程序主逻辑代码|
|ui_todo.py|Qt Designer 导出的 UI 代码，可自行修改|
|todo_icon.ico|程序窗口图标|
|tasks.json|自动生成，任务数据储存文件|
|LICENSE|MIT 开源协议文件|
|README.md|项目说明文档|

## License

This project is open‑source under the **MIT License**.
See the [LICENSE](./LICENSE) file for full license text.
