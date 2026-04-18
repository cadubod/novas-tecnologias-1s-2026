{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "a0bcb93e-8f08-4fe8-b00f-08bd75b7806d",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "=== SISTEMA DE MATRIZES INICIADO ===\n",
      "\n",
      "[Operação 1] Transpondo a Matriz A:\n",
      "[1, 4]\n",
      "[2, 5]\n",
      "[3, 6]\n",
      "\n",
      "[Operação 2] Multiplicando Matriz A por Matriz B:\n",
      "[31, 19]\n",
      "[0, 0]\n",
      "\n",
      "=== SISTEMA FINALIZADO ===\n"
     ]
    }
   ],
   "source": [
    "import matriz\n",
    "\n",
    "def iniciar_sistema():\n",
    "    print(\"=== SISTEMA DE MATRIZES INICIADO ===\")\n",
    "    \n",
    "    matriz_a = [\n",
    "        [1, 2, 3],\n",
    "        [4, 5, 6]\n",
    "    ] \n",
    "    \n",
    "    matriz_b = [\n",
    "        [7, 8],\n",
    "        [9, 1],\n",
    "        [2, 3]\n",
    "    ] \n",
    "\n",
    "    print(\"\\n[Operação 1] Transpondo a Matriz A:\")\n",
    "    transposta_a = matriz.transpor_matriz(matriz_a) \n",
    "    for linha in transposta_a:\n",
    "        print(linha)\n",
    "\n",
    "    print(\"\\n[Operação 2] Multiplicando Matriz A por Matriz B:\")\n",
    "    resultado = matriz.multiplicar_matrizes(matriz_a, matriz_b)\n",
    "    \n",
    "    if resultado:\n",
    "        for linha in resultado:\n",
    "            print(linha)\n",
    "    \n",
    "    print(\"\\n=== SISTEMA FINALIZADO ===\")\n",
    "\n",
    "if __name__ == \"__main__\":\n",
    "    iniciar_sistema()"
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
