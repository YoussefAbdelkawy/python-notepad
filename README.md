# Simple Python Notepad

A minimalist text editor built with Python and Tkinter. This lightweight notepad application provides basic text editing functionality with a clean, simple interface.

## Features

- 📝 **Create & Edit Text** - Write and edit text documents
- 📂 **Open Files** - Load existing `.txt` files
- 💾 **Save Files** - Save your work to text files
- 🧹 **Clear All** - Quickly clear the entire text area
- 🚪 **Exit** - Close the application
- 🎨 **Simple UI** - Clean interface with cream-colored text area

## Requirements

- Python 3.x
- Tkinter (included with standard Python installation)

## Installation

1. Save the Python script as `notepad.py`
2. No additional installations needed!

## Usage

Run the application:
```bash
python notepad.py
```

### Controls

| Button | Function |
|--------|----------|
| **Open** | Open an existing text file |
| **Save** | Save current text to a file |
| **Clear** | Delete all text from the editor |
| **Exit** | Close the application |

## Interface

- **Top Panel**: Four buttons for main actions (Open, Save, Clear, Exit)
- **Text Area**: Large cream-colored area for typing and editing text
- **Dimensions**: 600x600 pixel window

## File Support

- Opens and saves `.txt` files
- Uses standard file dialog for file selection
- UTF-8 encoding support

## Code Structure

```
notepad.py
├── Functions
│   ├── saveFile()    - Save text to file
│   ├── clearFile()   - Clear text area
│   └── openFile()    - Load text from file
└── UI Components
    ├── Main window (600x600)
    ├── Button frame
    ├── Action buttons
    └── Text area
```

## Customization

You can easily modify:
- **Window size**: Change `canvas.geometry("600x600")`
- **Text area color**: Modify `bg='#F9DDA4'`
- **Font**: Change `font=("Arial",12)`
- **Button colors**: Adjust `bg="White"`

## Example Usage

1. **Creating a new document**: Just start typing!
2. **Opening a file**: Click "Open" and select a `.txt` file
3. **Saving**: Click "Save" and choose where to save
4. **Starting over**: Use "Clear" to erase all text

## Limitations

- Only supports `.txt` files
- No formatting options (bold, italic, etc.)
- No undo/redo functionality
- Single document interface (no tabs)

## Future Improvements

Potential enhancements you could add:
- [ ] Keyboard shortcuts (Ctrl+S for save, etc.)
- [ ] Find and replace feature
- [ ] Word wrap toggle
- [ ] Character/word count
- [ ] Multiple file tabs
- [ ] Dark mode
- [ ] Font selection
- [ ] Print support

## License

Feel free to use, modify, and distribute this code for any purpose.

## Contributing

Simple and open for improvements! Feel free to:
- Add new features
- Fix bugs
- Improve the UI
- Enhance functionality

## Acknowledgments

- Built with Python's Tkinter library
- Inspired by classic simple text editors
- Great for learning GUI programming basics

---

**Note**: This is a basic notepad application perfect for learning GUI programming or for simple text editing tasks. For advanced features, consider using more sophisticated text editors.

*Happy Coding!* 🚀
