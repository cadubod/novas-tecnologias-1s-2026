{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "6ffa863d-5106-45a6-95bf-ceb99f825fab",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "[[1, 3, 5], [2, 4, 6]]\n"
     ]
    }
   ],
   "source": [
    "def transpor_matriz(matriz):\n",
    "    linhas = len(matriz)\n",
    "    colunas = len(matriz[0])\n",
    "    transposta = [[0 for _ in range(linhas)] for _ in range(colunas)]\n",
    "\n",
    "    for i in range(linhas):\n",
    "        for j in range(colunas):\n",
    "            transposta[j][i] = matriz[i][j]\n",
    "\n",
    "    return transposta\n",
    "\n",
    "def multi_matriz(mulmatriz):\n",
    "    \n",
    "\n",
    "m = [[1, 2], [3, 4], [5, 6]]\n",
    "print(transpor_matriz(m))"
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
