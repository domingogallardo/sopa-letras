import sys

class WordSearch:
    def __init__(self, puzzle, dictionary_file='english-words.txt'):
        self.puzzle = puzzle
        self.dictionary = set()

        try:
            with open(dictionary_file, 'r', encoding='utf-8') as f:
                for line in f:
                    palabra = line.strip().upper()
                    if palabra:
                        self.dictionary.add(palabra)
        except FileNotFoundError:
            print(f"No se ha encontrado el fichero {dictionary_file}. "
                  "La verificación de palabras no funcionará.")

    def is_valid_puzzle(self):
        if not self.puzzle:
            return False
        row_length = len(self.puzzle[0])
        for row in self.puzzle:
            if len(row) != row_length:
                return False
        return True

    def meets_criteria(self, word):
        return word.upper() in self.dictionary

    def get_all_horizontal_sequences_with_positions(self, min_length=2):
        results = []
        for row_idx, row in enumerate(self.puzzle):
            row_str = "".join(row)
            row_len = len(row_str)
            for start_col in range(row_len):
                for end_col in range(start_col + min_length, row_len + 1):
                    substring = row_str[start_col:end_col]
                    print(substring)
                    if self.meets_criteria(substring):
                        results.append((substring, (row_idx, start_col), (row_idx, end_col - 1)))
        return results

    def get_all_vertical_sequences_with_positions(self, min_length=2):
        results = []
        if not self.is_valid_puzzle():
            return results

        rows = len(self.puzzle)
        cols = len(self.puzzle[0])
        for col in range(cols):
            col_chars = []
            positions = []
            for row in range(rows):
                col_chars.append(self.puzzle[row][col])
                positions.append((row, col))

            col_str = "".join(col_chars)
            col_len = len(col_str)
            for start in range(col_len):
                for end in range(start + min_length, col_len + 1):
                    substring = col_str[start:end]
                    if self.meets_criteria(substring):
                        start_pos = positions[start]
                        end_pos = positions[end - 1]
                        results.append((substring, start_pos, end_pos))
        return results

    def get_all_diagonal_sequences_tl_br_with_positions(self, min_length=2):
        results = []
        if not self.is_valid_puzzle():
            return results

        rows = len(self.puzzle)
        cols = len(self.puzzle[0])

        def diagonal_from(r, c):
            diagonal_chars = []
            diagonal_positions = []
            row, col = r, c
            while row < rows and col < cols:
                diagonal_chars.append(self.puzzle[row][col])
                diagonal_positions.append((row, col))
                row += 1
                col += 1
            return "".join(diagonal_chars), diagonal_positions

        for start_col in range(cols):
            diag_str, diag_positions = diagonal_from(0, start_col)
            length = len(diag_str)
            for start in range(length):
                for end in range(start + min_length, length + 1):
                    substring = diag_str[start:end]
                    if self.meets_criteria(substring):
                        start_pos = diag_positions[start]
                        end_pos = diag_positions[end - 1]
                        results.append((substring, start_pos, end_pos))

        for start_row in range(1, rows):
            diag_str, diag_positions = diagonal_from(start_row, 0)
            length = len(diag_str)
            for start in range(length):
                for end in range(start + min_length, length + 1):
                    substring = diag_str[start:end]
                    if self.meets_criteria(substring):
                        start_pos = diag_positions[start]
                        end_pos = diag_positions[end - 1]
                        results.append((substring, start_pos, end_pos))

        return results

    def get_all_diagonal_sequences_tr_bl_with_positions(self, min_length=2):
        results = []
        if not self.is_valid_puzzle():
            return results

        rows = len(self.puzzle)
        cols = len(self.puzzle[0])

        def diagonal_from(r, c):
            diagonal_chars = []
            diagonal_positions = []
            row, col = r, c
            while row < rows and col >= 0:
                diagonal_chars.append(self.puzzle[row][col])
                diagonal_positions.append((row, col))
                row += 1
                col -= 1
            return "".join(diagonal_chars), diagonal_positions

        for start_col in range(cols):
            diag_str, diag_positions = diagonal_from(0, start_col)
            length = len(diag_str)
            for start in range(length):
                for end in range(start + min_length, length + 1):
                    substring = diag_str[start:end]
                    if self.meets_criteria(substring):
                        start_pos = diag_positions[start]
                        end_pos = diag_positions[end - 1]
                        results.append((substring, start_pos, end_pos))

        for start_row in range(1, rows):
            diag_str, diag_positions = diagonal_from(start_row, cols - 1)
            length = len(diag_str)
            for start in range(length):
                for end in range(start + min_length, length + 1):
                    substring = diag_str[start:end]
                    if self.meets_criteria(substring):
                        start_pos = diag_positions[start]
                        end_pos = diag_positions[end - 1]
                        results.append((substring, start_pos, end_pos))

        return results

def main():
    if len(sys.argv) < 3:
        print("Uso: python wordsearch.py fichero_sopa fichero_diccionario")
        sys.exit(1)

    puzzle_file = sys.argv[1]
    dictionary_file = sys.argv[2]

    # Leemos la sopa de letras desde el fichero de texto
    puzzle = []
    with open(puzzle_file, 'r', encoding='utf-8') as f:
        for line in f:
            puzzle.append(list(line.strip()))

    # Creamos la instancia de WordSearch con la sopa y el diccionario
    ws = WordSearch(puzzle, dictionary_file)

    # Obtenemos todas las secuencias válidas
    found_words = []
    found_words.extend(ws.get_all_horizontal_sequences_with_positions(min_length=3))
    found_words.extend(ws.get_all_vertical_sequences_with_positions(min_length=3))
    found_words.extend(ws.get_all_diagonal_sequences_tl_br_with_positions(min_length=3))
    found_words.extend(ws.get_all_diagonal_sequences_tr_bl_with_positions(min_length=3))

    # Imprimimos las palabras encontradas junto a sus posiciones
    for word, start_pos, end_pos in found_words:
        print(f"{word} se ha encontrado desde {start_pos} hasta {end_pos}")

if __name__ == "__main__":
    main()
