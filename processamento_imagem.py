import cv2
import matplotlib.pyplot as plt

# Carregar imagem
imagem = cv2.imread('imagens/imagem_exemplo.jpg')

# Verificar se a imagem foi carregada corretamente
if imagem is None:
    print("Erro ao carregar a imagem.")
    exit()

# Converter BGR para RGB
imagem_rgb = cv2.cvtColor(imagem, cv2.COLOR_BGR2RGB)

# Converter para escala de cinza
imagem_cinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)

# Aplicar binarização
_, imagem_binaria = cv2.threshold(imagem_cinza, 127, 255, cv2.THRESH_BINARY)

# Salvar imagens processadas
cv2.imwrite('resultados/imagem_cinza.jpg', imagem_cinza)
cv2.imwrite('resultados/imagem_binaria.jpg', imagem_binaria)

# Exibir imagens
plt.figure(figsize=(12,5))

plt.subplot(1,3,1)
plt.title('Imagem Original')
plt.imshow(imagem_rgb)
plt.axis('off')

plt.subplot(1,3,2)
plt.title('Escala de Cinza')
plt.imshow(imagem_cinza, cmap='gray')
plt.axis('off')

plt.subplot(1,3,3)
plt.title('Imagem Binarizada')
plt.imshow(imagem_binaria, cmap='gray')
plt.axis('off')

plt.show()
