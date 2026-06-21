# CustomView — Blender 插件

> 打破世界坐标束缚，重新定义你的专属 3D 视图基准

---

## 简介

CustomView 是一款为 3D 艺术家量身定制的视角重构插件。

在雕刻、手办制作、零件装配等场景中，模型常常处于倾斜或旋转的世界坐标下，Blender 原生的前/后/左/右视图切换会完全失效。CustomView 允许你以**任意角度**作为全新的「前视图」基准，随后通过饼图菜单一键切换六个方向，所有视角均基于该自定义角度精确对齐。

---

## 安装

1. 下载本仓库（ZIP 或 Clone）
2. 打开 Blender → **编辑 → 偏好设置 → 插件**
3. 点击右上角 **从磁盘安装** → 选择 `CustomView` 文件夹（或压缩包）
4. 在插件列表中搜索 `CustomView` 并勾选启用

> Blender 版本要求：4.0 及以上

---

## 使用方法

### 第一步：锚定视角
将 3D 视图旋转到你想作为「前视图」的方向，然后：
- 按 **`` ` ``（反引号）** 打开饼图菜单 → 点击「锚定视角」
- 或直接按 **`Shift + \``** 立即锚定，无需打开菜单
- 或点击 3D 视图顶部 Header 中的 **「○ CustomView 未锚定」** 按钮

### 第二步：切换方向视图
锚定后，按 **`` ` ``** 打开饼图菜单，选择方向：

| 位置 | 方向 |
|------|------|
| ← 左 | 左视图 |
| → 右 | 右视图 |
| ↑ 上 | 顶视图 |
| ↓ 下 | 底视图 |
| ↖ 左上 | 前视图 |
| ↗ 右上 | 后视图 |
| ↘ 右下 | 锚定 / 重新锚定 |
| ↙ 左下 | 清除锚定 |

### 第三步：清除锚定
点击 Header 中的 **「● CustomView 已锚定」** 按钮，或在饼图菜单中选择「清除锚定」，恢复世界坐标视图模式。

---

## 快捷键一览

| 快捷键 | 功能 |
|--------|------|
| `` ` `` | 打开 CustomView 饼图菜单 |
| `Shift + \`` | 直接锚定当前视角 |

---

## 文件结构

```
CustomView/
├── __init__.py      # 插件注册信息
├── operators.py     # 核心逻辑（锚定、视角切换）
├── pie_menu.py      # 饼图菜单 UI 及 Header 按钮
└── keymaps.py       # 快捷键绑定
```

---

## 上传到 GitHub（维护者指南）

> 首次上传已完成。后续更新流程：

```powershell
# 进入插件目录
cd "C:\Users\supokede\AppData\Roaming\Blender Foundation\Blender\5.0\scripts\addons\CustomView"

# 查看修改了哪些文件
git status

# 暂存所有改动（或指定文件）
git add .

# 提交，写清楚本次改动内容
git commit -m "描述本次修改内容"

# 推送到 GitHub
git push
```

### 常用命令

```powershell
# 查看提交历史
git log --oneline

# 撤销最近一次未推送的提交（保留文件改动）
git reset --soft HEAD~1

# 查看远程仓库地址
git remote -v
```

---

## License

MIT License
