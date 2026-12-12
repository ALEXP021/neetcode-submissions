class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for s in strs:
            res.append(str(len(s)) + "#" + s)
        return "".join(res)

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            # 1. Находим позицию решетки '#'
            j = i
            while s[j] != '#':
                j += 1
            
            # 2. Число до решетки — это длина следующей строки
            length = int(s[i:j])
            
            # 3. Вычисляем начало и конец самой строки
            start = j + 1
            end = start + length
            
            # 4. Вырезаем строку и добавляем в результат
            res.append(s[start:end])
            
            # 5. Сдвигаем указатель i на начало следующей закодированной строки
            i = end
            
        return res
