{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 12,
   "id": "bc0c09fb-1ca6-4be5-9fdc-1e820b60774c",
   "metadata": {},
   "outputs": [],
   "source": [
    "def transpor_matriz(matriz):\n",
    "    linhas = len(matriz)\n",
    "    colunas = len(matriz[0])\n",
    "    \n",
    "    transposta = [[0 for _ in range(linhas)] for _ in range(colunas)]\n",
    "    \n",
    "    for i in range(linhas):\n",
    "        for j in range(colunas):\n",
    "            transposta[j][i] = matriz[i][j]\n",
    "            \n",
    "    return transposta\n",
    "\n",
    "def multiplicar_matrizes(A, B):\n",
    "    linhas_A = len(A)\n",
    "    colunas_A = len(A[0])\n",
    "    linhas_B = len(B)\n",
    "    colunas_B = len(B[0])\n",
    "\n",
    "    if colunas_A != linhas_B:\n",
    "        print(\"Erro: O número de colunas de A deve ser igual ao de linhas de B!\")\n",
    "        return None\n",
    "\n",
    "    resultante = [[0 for _ in range(colunas_B)] for _ in range(linhas_A)]\n",
    "\n",
    "    for i in range (linhas_A):\n",
    "        for j in range (colunas_B):\n",
    "            for k in range (colunas_A):\n",
    "                resultante[i][j] += A[i][k] * B[k][j]\n",
    "\n",
    "    return resultante"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.11.6"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
