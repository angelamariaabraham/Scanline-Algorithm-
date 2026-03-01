import tkinter as tk


BOARD_SIZE = 400
SQUARE_SIZE = BOARD_SIZE // 8
FRAME_THICKNESS = 40  
OFFSET = 60 + FRAME_THICKNESS  

class ChessboardApp:
    def __init__(self, root):
        self.root = root
        self.root.title("CGIP: Professional Chessboard")
        self.root.geometry("650x750") 

        
        self.btn_frame = tk.Frame(root)
        self.btn_frame.pack(side="top", fill="x", pady=10)
        
        self.btn_draw = tk.Button(
            self.btn_frame, 
            text="GENERATE CHESS BOARD", 
            command=self.generate, 
            font=('Arial', 11, 'bold'),
            bg="#2C3E50", 
            fg="white",
            padx=20
        )
        self.btn_draw.pack()
        
        
        self.canvas = tk.Canvas(root, width=650, height=650, bg="#FFFFFF", highlightthickness=0)
        self.canvas.pack()

    def smooth_frame_fill(self, x, y, size, thickness):

        for i in range(thickness):
            r = 100 + (i // 2)
            g = 50 + (i // 4)
            b = 20
            color = f'#{r:02x}{g:02x}{b:02x}'
            
            x1, y1 = x + i, y + i
            x2, y2 = x + size - i, y + size - i
            
           
            self.canvas.create_rectangle(x1, y1, x2, y2, outline=color)

    def scanline_fill(self, x_start, y_start, width, height, color):
        
        for y in range(int(y_start), int(y_start + height)):
            self.canvas.create_line(x_start, y, x_start + width, y, fill=color)
            self.root.update()
            self.root.after(1)

    def generate(self):
        self.btn_draw.config(state="disabled", text="RENDERING...")
        self.canvas.delete("all")
        
        
        f_x, f_y = OFFSET - FRAME_THICKNESS, OFFSET - FRAME_THICKNESS
        f_size = BOARD_SIZE + (FRAME_THICKNESS * 2)
        self.smooth_frame_fill(f_x, f_y, f_size, FRAME_THICKNESS)
        
        
        self.scanline_fill(OFFSET, OFFSET, BOARD_SIZE, BOARD_SIZE, "#D6C8C8")

        for row in range(8):
            for col in range(8):
                if (row + col) % 2 != 0:
                    x = OFFSET + (col * SQUARE_SIZE)
                    y = OFFSET + (row * SQUARE_SIZE)
                    self.scanline_fill(x, y, SQUARE_SIZE, SQUARE_SIZE, "#000000") 
            self.root.update()
            self.root.after(100)

        letters = "ABCDEFGH"
        for i in range(8):
            pos = OFFSET + (i * SQUARE_SIZE) + (SQUARE_SIZE // 2)
            
            self.canvas.create_text(pos, OFFSET - 20, text=letters[i], fill="#FFFFFF", font=("Arial", 10, "bold"))
            self.canvas.create_text(pos, OFFSET + BOARD_SIZE + 20, text=letters[i], fill="#FFFFFF", font=("Arial", 10, "bold"))
            
            side_pos = OFFSET + (i * SQUARE_SIZE) + (SQUARE_SIZE // 2)
            self.canvas.create_text(OFFSET - 20, side_pos, text=str(8-i), fill="#FFFFFF", font=("Arial", 10, "bold"))
            self.canvas.create_text(OFFSET + BOARD_SIZE + 20, side_pos, text=str(8-i), fill=    "#FFFFFF", font=("Arial", 10, "bold"))

        
         
        
        self.btn_draw.config(state="normal", text="GENERATE BOARD")

if __name__ == "__main__":
    root = tk.Tk()
    app = ChessboardApp(root)
    root.mainloop()