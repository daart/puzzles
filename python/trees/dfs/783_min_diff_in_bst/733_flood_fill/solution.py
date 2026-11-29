def floodFill(image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
    source_color = image[sr][sc]
    rows = len(image)
    cols = len(image[0])

    if source_color == color:
        return image

    def dfs(row, col):
        if (row >= rows or row < 0 or col >= cols or col < 0 or image[row][col] != source_color):
            return 
        
        image[row][col] = color

        dfs(row - 1, col)
        dfs(row, col + 1)
        dfs(row + 1, col)
        dfs(row, col - 1)
    
    dfs(sr, sc)

    return image
