class PlateRecognizerTuringMachine:
    def __init__(self, plate):
        self.plate = plate
        self.blank = "_"
        self.tape = list(plate) + [self.blank]
        self.head = 0
        self.state = "q0"
        self.step_counter = 0

    def is_digit(self, symbol):
        return symbol in "0123456789"

    def is_uppercase_letter(self, symbol):
        return symbol in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    def tape_as_string(self):
        return "".join(self.tape)

    def print_step(self, read_symbol, move):
        print(
            f"Adım {self.step_counter:03d} | "
            f"Durum: {self.state:10s} | "
            f"Okunan: {read_symbol:2s} | "
            f"Hareket: {move:5s} | "
            f"Bant: {self.tape_as_string()}"
        )
        self.step_counter += 1

    def move_head(self, direction):
        if direction == "R":
            self.head += 1
            if self.head >= len(self.tape):
                self.tape.append(self.blank)
        elif direction == "L":
            if self.head > 0:
                self.head -= 1
        elif direction == "S":
            pass

    def transition(self, new_state, move="R"):
        read_symbol = self.tape[self.head]
        self.print_step(read_symbol, move)
        self.state = new_state
        self.move_head(move)

    def reject(self):
        read_symbol = self.tape[self.head] if self.head < len(self.tape) else self.blank
        self.print_step(read_symbol, "S")
        self.state = "q_reject"
        print("\nSonuç: RED")

    def accept(self):
        read_symbol = self.tape[self.head] if self.head < len(self.tape) else self.blank
        self.print_step(read_symbol, "S")
        self.state = "q_accept"
        print("\nSonuç: KABUL")

    def run(self):
        print("\nBaşlangıç bandı:", self.tape_as_string())
        print("\nAdım adım Turing Makinesi çalışması:\n")

        # q0: 1. karakter rakam olmalı
        self.state = "q0"
        if self.is_digit(self.tape[self.head]):
            self.transition("q1", "R")
        else:
            self.reject()
            return

        # q1: 2. karakter rakam olmalı
        self.state = "q1"
        if self.is_digit(self.tape[self.head]):
            self.transition("q2", "R")
        else:
            self.reject()
            return

        # q2: 3. karakter büyük harf olmalı
        self.state = "q2"
        if self.is_uppercase_letter(self.tape[self.head]):
            self.transition("q3", "R")
        else:
            self.reject()
            return

        # q3: 4. karakter büyük harf olmalı
        self.state = "q3"
        if self.is_uppercase_letter(self.tape[self.head]):
            self.transition("q4", "R")
        else:
            self.reject()
            return

        # q4: 5. karakter rakam olmalı
        self.state = "q4"
        if self.is_digit(self.tape[self.head]):
            self.transition("q5", "R")
        else:
            self.reject()
            return

        # q5: 6. karakter rakam olmalı
        self.state = "q5"
        if self.is_digit(self.tape[self.head]):
            self.transition("q6", "R")
        else:
            self.reject()
            return

        # q6: 7. karakter rakam olmalı
        self.state = "q6"
        if self.is_digit(self.tape[self.head]):
            self.transition("q7", "R")
        else:
            self.reject()
            return

        # q7: giriş bitmiş olmalı, yani boşluk görülmeli
        self.state = "q7"
        if self.tape[self.head] == self.blank:
            self.accept()
        else:
            self.reject()


def main():
    print("Turing Makinesi ile Araç Plaka Formatı Tanıyıcı")
    print("Format: NNLLNNN")
    print("N = Rakam, L = Büyük harf")
    print("-----------------------------------------------")

    plate = input("Plaka giriniz: ")

    machine = PlateRecognizerTuringMachine(plate)
    machine.run()


if __name__ == "__main__":
    main()