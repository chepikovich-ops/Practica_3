from shifri import message
def main():
    msg = message()
    #цезарь
    msg.cesar = "Как две капли воды"
    #зашифрованный текст напрямую
    print("Цезарь (шифровка):", msg._cesar)
    #расшифровка
    print("Цезарь (дешифровка):", msg.cesar)
    print()
    #атбаш
    msg.atbash = "Like two peas in a pod"
    print("Атбаш (шифровка):", msg._atbash)
    print("Атбаш (дешифровка):", msg.atbash)
if __name__ == "__main__":
    main()