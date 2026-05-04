# $language = "python3"
# $interface = "1.0"

def Main():
    crt.Screen.Synchronous = True
    crt.Screen.IgnoreEscape = True

    crt.Screen.Send("enable" + '\r')
    crt.Screen.WaitForString("#")
    crt.Screen.Send("configure terminal" + '\r')
    crt.Screen.WaitForString("#")
    crt.Screen.Send("line con 0" + '\r')
    crt.Screen.WaitForString("#")
    crt.Screen.Send("logging synchronous" + '\r')
    crt.Screen.WaitForString("#")
    crt.Screen.Send("exit" + '\r')
    crt.Screen.WaitForString("#")
    crt.Screen.Send("no ip domain-lookup" + '\r')
    crt.Screen.WaitForString("#")
    crt.Screen.Send("exit" + '\r')
    crt.Screen.WaitForString("#")
    crt.Screen.Send("wr" + '\r')
    crt.Screen.WaitForString("#")

Main()