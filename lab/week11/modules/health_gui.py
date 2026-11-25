import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from health_logic import *

class HealthGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("건강 관리 시스템")
        self.root.geometry("800x520")
        self.user_list = []

        self._build_ui()

    def _build_ui(self):
        # 1. 인원 추가 영역
        add_frame = ttk.LabelFrame(self.root, text="1. 인원 추가", padding=10)
        add_frame.pack(fill="x", padx=12, pady=6)

        ttk.Label(add_frame, text="이름:").grid(row=0, column=0, padx=4)
        self.ent_name = ttk.Entry(add_frame, width=10)
        self.ent_name.grid(row=0, column=1, padx=4)

        ttk.Label(add_frame, text="생년:").grid(row=0, column=2, padx=4)
        self.ent_year = ttk.Entry(add_frame, width=8)
        self.ent_year.grid(row=0, column=3, padx=4)

        ttk.Label(add_frame, text="성별(남/여):").grid(row=0, column=4, padx=4)
        self.combo_sex = ttk.Combobox(add_frame, values=["남", "여"], width=4, state="readonly")
        self.combo_sex.current(0)
        self.combo_sex.grid(row=0, column=5, padx=4)

        ttk.Label(add_frame, text="몸무게(kg):").grid(row=0, column=6, padx=4)
        self.ent_weg = ttk.Entry(add_frame, width=8)
        self.ent_weg.grid(row=0, column=7, padx=4)

        ttk.Label(add_frame, text="키(cm):").grid(row=0, column=8, padx=4)
        self.ent_heg = ttk.Entry(add_frame, width=8)
        self.ent_heg.grid(row=0, column=9, padx=4)

        ttk.Button(add_frame, text="추가", command=self.gui_add).grid(row=0, column=10, padx=8)

        # 2. 검색 및 수정 영역
        edit_frame = ttk.LabelFrame(self.root, text="3. 검색 / 4. 수정", padding=10)
        edit_frame.pack(fill="x", padx=12, pady=6)

        ttk.Label(edit_frame, text="대상 이름:").grid(row=0, column=0, padx=4)
        self.ent_target = ttk.Entry(edit_frame, width=12)
        self.ent_target.grid(row=0, column=1, padx=4)
        ttk.Button(edit_frame, text="검색 및 상세조회", command=self.gui_search).grid(row=0, column=2, padx=4)

        ttk.Label(edit_frame, text="|  수정 항목:").grid(row=0, column=3, padx=4)
        # 기존 retouch의 keymapping = {1: "name", 2: "year", 3: "sex", 4: "heg", 5: "weg"} 기준
        self.combo_field = ttk.Combobox(
            edit_frame,
            values=["1. 이름", "2. 생년", "3. 성별", "4. 키(heg)", "5. 몸무게(weg)"],
            width=12,
            state="readonly"
        )
        self.combo_field.current(0)
        self.combo_field.grid(row=0, column=4, padx=4)

        ttk.Label(edit_frame, text="변경값:").grid(row=0, column=5, padx=4)
        self.ent_replace = ttk.Entry(edit_frame, width=12)
        self.ent_replace.grid(row=0, column=6, padx=4)
        ttk.Button(edit_frame, text="수정 실행", command=self.gui_retouch).grid(row=0, column=7, padx=6)

        # 3. 목록 조회 (Treeview)
        list_frame = ttk.LabelFrame(self.root, text="2. 목록 조회", padding=10)
        list_frame.pack(fill="both", expand=True, padx=12, pady=6)

        cols = ("name", "year", "sex", "heg", "weg", "bmi", "state", "id")
        headers = ("이름", "생년", "성별", "키(cm)", "몸무게(kg)", "BMI", "상태", "ID")
        self.tree = ttk.Treeview(list_frame, columns=cols, show="headings", height=10)

        for col, h in zip(cols, headers):
            self.tree.heading(col, text=h)
            self.tree.column(col, width=90, anchor="center")

        self.tree.pack(side="left", fill="both", expand=True)
        sb = ttk.Scrollbar(list_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=sb.set)
        sb.pack(side="right", fill="y")

        # 4. 하단 통계 및 파일 입출력 버튼
        bottom_frame = ttk.Frame(self.root, padding=10)
        bottom_frame.pack(fill="x", padx=12, pady=4)

        ttk.Button(bottom_frame, text="목록 새로고침", command=self.refresh_list).pack(side="left", padx=4)
        ttk.Button(bottom_frame, text="5. 통계 조회", command=self.gui_stats).pack(side="left", padx=4)

        ttk.Button(bottom_frame, text="7. JSON 저장", command=lambda: self.gui_save("json")).pack(side="right", padx=4)
        ttk.Button(bottom_frame, text="7. TXT 저장", command=lambda: self.gui_save("txt")).pack(side="right", padx=4)
        ttk.Button(bottom_frame, text="6. JSON 불러오기", command=lambda: self.gui_load("json")).pack(side="right", padx=4)
        ttk.Button(bottom_frame, text="6. TXT 불러오기", command=lambda: self.gui_load("txt")).pack(side="right", padx=4)

    def refresh_list(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for user in self.user_list:
            self.tree.insert("", "end", values=user.to_list())

    def gui_add(self):
        try:
            name = self.ent_name.get().strip()
            year = int(self.ent_year.get().strip())
            sex = self.combo_sex.get()
            weg = float(self.ent_weg.get().strip())
            heg = float(self.ent_heg.get().strip())

            if not name:
                messagebox.showwarning("경고", "이름을 입력하세요.")
                return
            if year <= 1900:
                messagebox.showwarning("경고", "1900년 이후만 입력할 수 있습니다.")
                return
            if weg <= 0 or heg <= 0:
                messagebox.showwarning("경고", "키와 몸무게는 0보다 큰 양수여야 합니다.")
                return

            person = add_register(name, year, sex, heg, weg)
            self.user_list.append(person)
            self.refresh_list()

            for ent in (self.ent_name, self.ent_year, self.ent_weg, self.ent_heg):
                ent.delete(0, tk.END)

        except ValueError:
            messagebox.showerror("입력 오류", "유효하지 않은 입력값입니다.")

    def gui_search(self):
        target = self.ent_target.get().strip()
        if not target:
            messagebox.showwarning("경고", "조회할 이름을 입력하세요.")
            return
        res = serech_the_name(self.user_list, target)
        messagebox.showinfo("검색 결과", str(res))

    def gui_retouch(self):
        target = self.ent_target.get().strip()
        replace_thing = self.ent_replace.get().strip()
        if not target or not replace_thing:
            messagebox.showwarning("경고", "대상 이름과 변경값을 모두 입력하세요.")
            return

        forwhat = int(self.combo_field.get().split(".")[0])
        try:
            if forwhat == 2:
                replace_thing = int(replace_thing)
            elif forwhat in (4, 5):
                replace_thing = float(replace_thing)

            retouch(self.user_list, target, forwhat, replace_thing)
            self.refresh_list()
            messagebox.showinfo("완료", "수정 요청이 반영되었습니다.")
        except ValueError:
            messagebox.showerror("입력 오류", "숫자 항목에는 숫자를 입력해주세요.")

    def gui_stats(self):
        if not self.user_list:
            messagebox.showinfo("통계 조회", "등록된 인원이 없습니다.")
            return
        messagebox.showinfo("통계 조회", statistics(self.user_list))

    def gui_load(self, file_type):
            path = filedialog.askopenfilename(
                filetypes=[("TXT 파일", "*.txt")] if file_type == "txt" else [("JSON 파일", "*.json")]
            )
            if not path:
                return

            try:
                if file_type == "txt":
                    data = read_txt(path)
                    if data is not None:
                        for row in data:
                            if not row or len(row) < 5:
                                continue
                            # 첫 칸이 PP2-로 시작하면 ID가 포함된 8칸 형식, 아니면 5칸 형식
                            if row[0].startswith("PP2-"):
                                person = add_register(row[1], int(row[2]), row[3], float(row[4]), float(row[5]))
                                person.id = row[0]
                            else:
                                person = add_register(row[0], int(row[1]), row[2], float(row[3]), float(row[4]))
                            self.user_list.append(person)

                else:
                    data = read_json(path)
                    if data is not None:
                        items = data if isinstance(data, list) else [data]
                        for item in items:
                            person = add_register(
                                item["name"], int(item["year"]), item["sex"],
                                float(item["height"]), float(item["weight"])
                            )
                            if "id" in item:
                                person.id = item["id"]
                            self.user_list.append(person)

                self.refresh_list()
                messagebox.showinfo("불러오기 완료", f"총 {len(self.user_list)}명의 데이터를 반영했습니다.")

            except Exception as e:
                messagebox.showerror("불러오기 오류", f"데이터 변환 중 오류가 발생했습니다:\n{e}")

    def gui_save(self, file_type):
        if not self.user_list:
            messagebox.showwarning("경고", "저장할 인원이 없습니다.")
            return
        path = filedialog.asksaveasfilename(
            defaultextension=f".{file_type}",
            filetypes=[("TXT 파일", "*.txt")] if file_type == "txt" else [("JSON 파일", "*.json")]
        )
        if not path:
            return
        try:
            if file_type == "txt":
                for person in self.user_list:
                    write_txt(path, person)
            else:
                for person in self.user_list:
                    write_json(path, person)
            messagebox.showinfo("저장 완료", "저장이 완료되었습니다.")
        except Exception as e:
            messagebox.showerror("저장 중 오류 발생", f"기존 DB 함수 실행 중 오류가 발생했습니다:\n{type(e).__name__}: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = HealthGUI(root)
    root.mainloop()