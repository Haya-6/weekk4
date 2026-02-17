{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "a06a5f0e-d9ad-4d49-827e-c65ba7e89e4d",
   "metadata": {},
   "outputs": [
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Enter a number:  98\n",
      "Enter a number:  9\n",
      "Enter a number:  9\n",
      "Enter a number:  9\n",
      "Enter a number:  9\n",
      "Enter a number:  9\n",
      "Enter a number:  9\n",
      "Enter a number:  9\n",
      "Enter a number:  9\n",
      "Enter a number:  9\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "The final sum is: 98\n"
     ]
    }
   ],
   "source": [
    "total_sum = 0\n",
    "\n",
    "for i in range(10):\n",
    "    num = int(input(\"Enter a number: \"))\n",
    "    \n",
    "    if num == 0:\n",
    "        break\n",
    "    \n",
    "    if num < 0:\n",
    "        continue\n",
    "        \n",
    "    if num % 2 == 0:\n",
    "        total_sum += num\n",
    "\n",
    "print(\"The final sum is:\", total_sum)\n",
    "\n",
    "\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "52977687-8092-44f2-862b-2bae9ab2596a",
   "metadata": {},
   "outputs": [
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Enter a number:  8\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "8 x 1 = 8\n",
      "8 x 2 = 16\n",
      "8 x 4 = 32\n",
      "8 x 5 = 40\n"
     ]
    }
   ],
   "source": [
    "num = int(input(\"Enter a number: \"))\n",
    "\n",
    "for i in range(1, 13):\n",
    "    product = num * i\n",
    "    \n",
    "    if product > 50:\n",
    "        break\n",
    "        \n",
    "    if i % 3 == 0:\n",
    "        continue\n",
    "        \n",
    "    print(num, \"x\", i, \"=\", product)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 6,
   "id": "d5743dd7-a5b1-4e01-901b-d879b336fd50",
   "metadata": {},
   "outputs": [
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Guess the secret number (1-20):  7\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Correct! You guessed it.\n",
      "Total valid attempts: 1\n"
     ]
    }
   ],
   "source": [
    "secret_number = 7\n",
    "attempts = 0\n",
    "\n",
    "while True:\n",
    "    guess = int(input(\"Guess the secret number (1-20): \"))\n",
    "    \n",
    "    if guess < 1 or guess > 20:\n",
    "        print(\"Invalid guess, try again.\")\n",
    "        continue\n",
    "    \n",
    "    attempts += 1\n",
    "    \n",
    "    if guess == secret_number:\n",
    "        print(\"Correct! You guessed it.\")\n",
    "        break\n",
    "    else:\n",
    "        print(\"Wrong guess, try again.\")\n",
    "\n",
    "print(\"Total valid attempts:\", attempts)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 7,
   "id": "ed4219aa-3310-45c9-8830-cb7f5e5027fc",
   "metadata": {},
   "outputs": [
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Enter a number n:  8\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Count of numbers divisible by 4: 1\n"
     ]
    }
   ],
   "source": [
    "n = int(input(\"Enter a number n: \"))\n",
    "count = 0\n",
    "\n",
    "for i in range(1, n + 1):\n",
    "    if i > 50:\n",
    "        break\n",
    "        \n",
    "    if i % 8 == 0:\n",
    "        continue\n",
    "        \n",
    "    if i % 4 == 0:\n",
    "        count += 1\n",
    "\n",
    "print(\"Count of numbers divisible by 4:\", count)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 8,
   "id": "25ccd5b9-4e31-413d-af3d-2e19e31b84c9",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "1 \n",
      "1 2 \n",
      "1 2 \n",
      "1 \n",
      "1 \n"
     ]
    }
   ],
   "source": [
    "for i in range(1, 6):\n",
    "    for j in range(1, i + 1):\n",
    "        if i * j > 6:\n",
    "            break\n",
    "            \n",
    "        if j == 3:\n",
    "            continue\n",
    "            \n",
    "        print(j, end=\" \")\n",
    "    print()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "f1ec4376-229e-4f85-b13d-1b0f27cb6a5f",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python [conda env:base] *",
   "language": "python",
   "name": "conda-base-py"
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
   "version": "3.13.9"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
