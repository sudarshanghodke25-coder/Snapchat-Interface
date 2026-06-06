import customtkinter as tk
from PIL import Image
import os


class StorisPage(tk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Application")
        self.resizable(True, True)
        self.geometry("400x700")
        self.configure(fg_color="#F4FF45")

        self.Top_Header()

        
        self.Page_frame = tk.CTkFrame(self, fg_color="#000", height=120)
        self.Page_frame.pack(fill="x", padx=2, pady=5)
        self.Page_frame.pack_propagate(False)
        
        
        self.Horizontal_Scroll = tk.CTkScrollableFrame(self.Page_frame,orientation="horizontal",fg_color="#333",height=100)
        self.Horizontal_Scroll.pack(fill="both", expand=True)
        
        self.Vertical_Scroll = tk.CTkScrollableFrame(
            self,
            orientation="vertical",
            fg_color="#fff"
        )
        self.Vertical_Scroll.pack(padx=2,pady=5,fill="both",expand=True)

        self.pageScroll()

        self.NavigationBar()

    def Top_Header(self):
        self.Head = tk.CTkFrame(self, height=70, fg_color="#fff")
        self.Head.pack(fill="x")

        self.page_name = tk.CTkLabel(
            self.Head,
            text="Stories",
            font=("Arial", 16),
            text_color="black"
        )
        self.page_name.pack(pady=5)

        profile_img = Image.open(os.path.join("App Material", "profile.jpeg"))
        self.profile_pic = tk.CTkImage(
            light_image=profile_img,
            dark_image=profile_img,
            size=(30, 30)
        )

        self.showprofile_pic = tk.CTkLabel(
            self.Head,
            image=self.profile_pic,
            text=""
        )
        self.showprofile_pic.place(x=5, y=34, anchor="sw")

        search_img = Image.open(os.path.join("App Material", "search.png"))
        self.search_add = tk.CTkImage(
            light_image=search_img,
            dark_image=search_img,
            size=(23, 23)
        )

        self.search_btn = tk.CTkButton(
            self.Head,
            text="",
            image=self.search_add,
            height=5,
            width=5
        )
        self.search_btn.place(x=60, y=35, anchor="sw")

        noti_img = Image.open(os.path.join("App Material", "notification.png"))
        self.noti_add = tk.CTkImage(
            light_image=noti_img,
            dark_image=noti_img,
            size=(23, 23)
        )

        self.noti_btn = tk.CTkButton(
            self.Head,
            text="",
            image=self.noti_add,
            height=5,
            width=5
        )
        self.noti_btn.place(x=260, y=35, anchor="sw")

        add_img = Image.open(os.path.join("App Material", "add.png"))
        self.add_img = tk.CTkImage(
            light_image=add_img,
            dark_image=add_img,
            size=(23, 23)
        )

        self.add_btn = tk.CTkButton(
            self.Head,
            text="",
            image=self.add_img,
            height=5,
            width=5
        )
        self.add_btn.place(x=310, y=35, anchor="sw")

        more_img = Image.open(os.path.join("App Material", "more.png"))
        self.more_add = tk.CTkImage(
            light_image=more_img,
            dark_image=more_img,
            size=(23, 23)
        )

        self.more_btn = tk.CTkButton(
            self.Head,
            text="",
            image=self.more_add,
            height=5,
            width=5
        )
        self.more_btn.place(x=360, y=35, anchor="sw")

    def NavigationBar(self):
        self.NavFrame = tk.CTkFrame(self, height=30, fg_color="#fff")
        self.NavFrame.pack(fill="x", side="bottom")

    def pageScroll(self):
      
      self.Page_frame = tk.CTkFrame(self.Vertical_Scroll,fg_color="#454323",height=200,width=150)
      self.Page_frame.pack(padx=2,pady=5,anchor="nw")

  
      for i in range(10):
          item = tk.CTkFrame(
              self.Horizontal_Scroll,
              width=50,
              height=50,
              fg_color="white"
          )
          item.pack(side="left", padx=5, pady=10)
  
          item.pack_propagate(False)
  
          tk.CTkLabel(
              item,
              text=f"{i+1}",
              text_color="black"
          ).pack(expand=True)

if __name__ == "__main__":
    app = StorisPage()
    app.mainloop()