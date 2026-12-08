Attribute VB_Name = "modAnalizaFunctie"
Option Explicit

' Sarcina 4 - Paradigma declarativa / scriptica (Excel + VBA)
' Tabelarea functiei f(x) = x^2 - 4x + 3 pe [a, b] cu pasul h.
' Valorile f(x) si statisticile sunt scrise ca FORMULE Excel (.Formula),
' nu sunt calculate in variabile VBA -> modificarea unui x recalculeaza tot.
'
' Parametri:  B1 = a,  B2 = b,  B3 = h
' Tabel:      D = x,   E = f(x)
' Sumar:      B5:B9 (etichete in A5:A9)

' Optional: pregateste foaia cu etichete si valorile implicite (a=-2, b=6, h=0.5)
Public Sub InitParametri()
    With ActiveSheet
        .Range("A1").Value = "a"
        .Range("A2").Value = "b"
        .Range("A3").Value = "h"
        .Range("B1").Value = -2
        .Range("B2").Value = 6
        .Range("B3").Value = 0.5
    End With
End Sub

Public Sub AnalizaFunctie()
    Dim ws As Worksheet
    Dim a As Double, b As Double, h As Double
    Dim n As Long, k As Long
    Dim ultimulRand As Long
    Dim zonaF As String
    Dim celula As Range

    Set ws = ActiveSheet

    ' --- 1. Citirea si validarea parametrilor din B1, B2, B3 ---
    If Not (IsNumeric(ws.Range("B1").Value) And IsNumeric(ws.Range("B2").Value) _
            And IsNumeric(ws.Range("B3").Value)) Or _
       IsEmpty(ws.Range("B1").Value) Or IsEmpty(ws.Range("B2").Value) Or _
       IsEmpty(ws.Range("B3").Value) Then
        MsgBox "Celulele B1, B2, B3 trebuie sa contina numere (a, b, h).", vbExclamation
        Exit Sub
    End If

    a = ws.Range("B1").Value
    b = ws.Range("B2").Value
    h = ws.Range("B3").Value

    If a >= b Then
        MsgBox "Trebuie sa fie indeplinita conditia a < b.", vbExclamation
        Exit Sub
    End If
    If h <= 0 Then
        MsgBox "Pasul h trebuie sa fie strict pozitiv.", vbExclamation
        Exit Sub
    End If

    ' --- 2. Curatarea rezultatelor anterioare ---
    ws.Range("D:E").Clear
    ws.Range("B5:B9").ClearContents

    ' --- 3. Tabelul: x_k = a + k*h (x_k <= b), f(x) ca formula Excel ---
    ws.Range("D1").Value = "x"
    ws.Range("E1").Value = "f(x)"
    ws.Range("D1:E1").Font.Bold = True

    n = Int((b - a) / h + 0.000000001)   ' numarul de pasi (cu mica toleranta numerica)
    For k = 0 To n
        ws.Cells(k + 2, 4).Value = a + k * h                      ' coloana D: x
        ws.Cells(k + 2, 5).Formula = "=D" & (k + 2) & "^2 - 4*D" & (k + 2) & " + 3"   ' coloana E: f(x)
    Next k

    ultimulRand = n + 2
    zonaF = "E2:E" & ultimulRand

    ' --- 4. Sumarul: formule declarative Excel in B5:B9 ---
    ws.Range("A5").Value = "Minim f(x)"
    ws.Range("A6").Value = "Maxim f(x)"
    ws.Range("A7").Value = "Media f(x)"
    ws.Range("A8").Value = "Nr. valori f(x) > 0"
    ws.Range("A9").Value = "Nr. radacini (f(x) = 0)"

    ws.Range("B5").Formula = "=MIN(" & zonaF & ")"
    ws.Range("B6").Formula = "=MAX(" & zonaF & ")"
    ws.Range("B7").Formula = "=AVERAGE(" & zonaF & ")"
    ws.Range("B8").Formula = "=COUNTIF(" & zonaF & ", "">0"")"
    ws.Range("B9").Formula = "=COUNTIF(" & zonaF & ", 0)"

    ' --- 5. Evidentierea radacinilor (f(x) = 0) cu fundal verde deschis ---
    ' Se citeste valoarea deja calculata de Excel din celula (nu se recalculeaza f in VBA).
    Application.Calculate
    For Each celula In ws.Range(zonaF).Cells
        If celula.Value = 0 Then
            celula.Interior.Color = RGB(198, 239, 206)   ' verde deschis
        End If
    Next celula

    ws.Columns("A:E").AutoFit
End Sub