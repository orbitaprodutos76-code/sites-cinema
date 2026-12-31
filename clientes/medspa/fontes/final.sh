A='"ang":58,"ele":38,"AM":0.0,"tam":1.4,"b":0.4,"c":0.24'
P=ve/bin/python
$P molda.py m_1.blend SELUNE m 900 36 B1m "{$A,\"REL\":0,\"key\":115,\"foco\":38}"; echo OK1
$P molda.py l_1.blend SELUNE d 1920 36 B1d "{$A,\"REL\":0,\"key\":95,\"foco\":32}"; echo OK2
$P molda.py m_1.blend SELUNE m 900 24 V1m "{$A,\"REL\":0.27,\"key\":115,\"foco\":38}"; echo OK3
$P feixe.py d 1920 40 F3d; $P feixe.py m 900 40 F3m; echo OK4
$P sala.py m 900 72 F2m; echo OK5
$P sala.py d 1920 72 F2d; echo FIM
