# Tmux Configuration

Personal tmux configuration with Emacs-style keybindings.

## Installation

```bash
# Clone this repo
git clone [your-repo-url] ~/code/tmux

# Create symlink
ln -sf ~/code/tmux/dottmux.conf ~/.tmux.conf

# Reload tmux config (inside tmux)
tmux source-file ~/.tmux.conf
```

## Key Bindings

### Copy Mode (Emacs-style)
Enter copy mode with `C-b [`

- **Movement**: C-f/b (char), C-n/p (line), C-a/e (line start/end), M-f/b (word)
- **Selection**: C-Space (start), M-w (copy), C-w (cut), C-g (cancel)
- **Search**: C-s (forward), C-r (backward)
- **Scrolling**: C-v (page down), M-v (page up)

### Window Management
- `C-b 2` - Split horizontally
- `C-b 3` - Split vertically
- `C-b 0` - Close pane
- `C-b 1` - Close other panes
- `C-b o` - Switch panes

### Copy/Paste
- `C-b C-y` - Paste
- `C-b M-y` - Choose from paste history

## System Clipboard (macOS)

To enable system clipboard integration:

1. Install reattach-to-user-namespace:
   ```bash
   brew install reattach-to-user-namespace
   ```

2. Uncomment the clipboard lines at the end of tmux.conf

3. Reload config