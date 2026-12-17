# Firestorm SIMD and FP Instructions

<video src="data:video/mp4;base64,AAAAHGZ0eXBpc29tAAACAGlzb21pc28ybXA0MQAAAAhmcmVlAAAAvG1kYXQAAAAfTgEFGkdWStxcTEM/lO/FETzRQ6gD7gAA7gIAA3EYgAAAAEgoAa8iNjAkszOL+e58c//cEe//0TT//scp1n/381P/RWP/zOW4QtxorfVogeh8nQDbQAAAAwAQMCcWUTAAAAMAAAMAAAMA84AAAAAVAgHQAyu+KT35E7gAADFgAAADABLQAAAAEgIB4AiS76MTkNbgAAF3AAAPSAAAABICAeAEn8+hBOTXYAADUgAAHRAAAAPibW9vdgAAAGxtdmhkAAAAAAAAAAAAAAAAAAAD6AAAAKcAAQAAAQAAAAAAAAAAAAAAAAEAAAAAAAAAAAAAAAAAAAABAAAAAAAAAAAAAAAAAABAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAgAAAw10cmFrAAAAXHRraGQAAAADAAAAAAAAAAAAAAABAAAAAAAAAKcAAAAAAAAAAAAAAAAAAAAAAAEAAAAAAAAAAAAAAAAAAAABAAAAAAAAAAAAAAAAAABAAAAAABAAAAAQAAAAAAAkZWR0cwAAABxlbHN0AAAAAAAAAAEAAACnAAAAAAABAAAAAAKFbWRpYQAAACBtZGhkAAAAAAAAAAAAAAAAAABdwAAAD6BVxAAAAAAAMWhkbHIAAAAAAAAAAHZpZGUAAAAAAAAAAAAAAABDb3JlIE1lZGlhIFZpZGVvAAAAAixtaW5mAAAAFHZtaGQAAAABAAAAAAAAAAAAAAAkZGluZgAAABxkcmVmAAAAAAAAAAEAAAAMdXJsIAAAAAEAAAHsc3RibAAAARxzdHNkAAAAAAAAAAEAAAEMaHZjMQAAAAAAAAABAAAAAAAAAAAAAAAAAAAAAAAQABAASAAAAEgAAAAAAAAAAQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAABj//wAAAHVodmNDAQIgAAAAsAAAAAAAPPAA/P36+gAACwOgAAEAGEABDAH//wIgAAADALAAAAMAAAMAPBXAkKEAAQAmQgEBAiAAAAMAsAAAAwAAAwA8oBQgQcCTDLYgV7kWVYC1CRAJAICiAAEACUQBwChkuNBTJAAAAApmaWVsAQAAAAATY29scm5jbHgACQAQAAkAAAAAEHBhc3AAAAABAAAAAQAAABRidHJ0AAAAAAAALPwAACz8AAAAKHN0dHMAAAAAAAAAAwAAAAIAAAPoAAAAAQAAAAEAAAABAAAD6AAAABRzdHNzAAAAAAAAAAEAAAABAAAAEHNkdHAAAAAAIBAQGAAAAChjdHRzAAAAAAAAAAMAAAABAAAAAAAAAAEAAAfQAAAAAgAAAAAAAAAcc3RzYwAAAAAAAAABAAAAAQAAAAQAAAABAAAAJHN0c3oAAAAAAAAAAAAAAAQAAABvAAAAGQAAABYAAAAWAAAAFHN0Y28AAAAAAAAAAQAAACwAAABhdWR0YQAAAFltZXRhAAAAAAAAACFoZGxyAAAAAAAAAABtZGlyYXBwbAAAAAAAAAAAAAAAACxpbHN0AAAAJKl0b28AAAAcZGF0YQAAAAEAAAAATGF2ZjYwLjMuMTAw" controls poster="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAABAAAAAQAQAAAAA3iMLMAAAAAXNSR0IArs4c6QAAAA5JREFUeNpj+P+fgRQEAP1OH+HeyHWXAAAAAElFTkSuQmCC"></video>

Switch to light modeSwitch to dark mode

**Apple Microarchitecture Research** by [Dougall Johnson](https://twitter.com/dougallj)

M1/A14 P-core (Firestorm): [Overview](https://dougallj.github.io/applecpu/firestorm.html) | [Base Instructions](https://dougallj.github.io/applecpu/firestorm-int.html) | [SIMD and FP Instructions](https://dougallj.github.io/applecpu/firestorm-simd.html)
M1/A14 E-core (Icestorm):  [Overview](https://dougallj.github.io/applecpu/icestorm.html) | [Base Instructions](https://dougallj.github.io/applecpu/icestorm-int.html) | [SIMD and FP Instructions](https://dougallj.github.io/applecpu/icestorm-simd.html)

**Firestorm SIMD and FP Instructions**

**LAT**: latency in cycles (cycles per instruction when latency bound)
**TP**: reciprocal throughput (cycles per instruction when throughput bound)
**Uops**: uop count (towards the pipeline width limit)
**Int**/**Mem**/**FP**: issue counts for each group of units (towards the one per unit per cycle limit)
**Units**: best guess of units used

                                          **LAT        TP       Uops     Int   Mem   FP    Units**

ABS                                       3          0.25     1        -     -     1     u11-14

 ABS (vector, 8B)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/ABS_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ABS_v_8B.html)     1        -     -     1     u11-14

 ABS (vector, 16B)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/ABS_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ABS_v_16B.html)     1        -     -     1     u11-14

 ABS (vector, 4H)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/ABS_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ABS_v_4H.html)     1        -     -     1     u11-14

 ABS (vector, 8H)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/ABS_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ABS_v_8H.html)     1        -     -     1     u11-14

 ABS (vector, 2S)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/ABS_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ABS_v_2S.html)     1        -     -     1     u11-14

 ABS (vector, 4S)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/ABS_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ABS_v_4S.html)     1        -     -     1     u11-14

 ABS (vector, 2D)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/ABS_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ABS_v_2D.html)     1        -     -     1     u11-14

 ABS (vector, D)                          [3](https://dougallj.github.io/applecpu/measurements/firestorm/ABS_v_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ABS_v_D.html)     1        -     -     1     u11-14

ADD                                       2          0.25     1        -     -     1     u11-14

 ADD (vector, 8B)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/ADD_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ADD_v_8B.html)     1        -     -     1     u11-14

 ADD (vector, 16B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/ADD_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ADD_v_16B.html)     1        -     -     1     u11-14

 ADD (vector, 4H)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/ADD_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ADD_v_4H.html)     1        -     -     1     u11-14

 ADD (vector, 8H)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/ADD_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ADD_v_8H.html)     1        -     -     1     u11-14

 ADD (vector, 2S)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/ADD_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ADD_v_2S.html)     1        -     -     1     u11-14

 ADD (vector, 4S)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/ADD_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ADD_v_4S.html)     1        -     -     1     u11-14

 ADD (vector, 2D)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/ADD_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ADD_v_2D.html)     1        -     -     1     u11-14

 ADD (vector, D)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/ADD_v_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ADD_v_D.html)     1        -     -     1     u11-14

ADDHN                                     3          0.25     1        -     -     1     u11-14

 ADDHN (vector, 8H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/ADDHN_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ADDHN_v_8H.html)     1        -     -     1     u11-14

 ADDHN (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/ADDHN_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ADDHN_v_4S.html)     1        -     -     1     u11-14

 ADDHN (vector, 2D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/ADDHN_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ADDHN_v_2D.html)     1        -     -     1     u11-14

ADDHN2                                    3          0.25     1        -     -     1     u11-14

 ADDHN2 (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/ADDHN2_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ADDHN2_v_8H.html)     1        -     -     1     u11-14

 ADDHN2 (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/ADDHN2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ADDHN2_v_4S.html)     1        -     -     1     u11-14

 ADDHN2 (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/ADDHN2_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ADDHN2_v_2D.html)     1        -     -     1     u11-14

ADDP                                      2          0.25     1        -     -     1     u11-14

 ADDP (scalar)                            [2](https://dougallj.github.io/applecpu/measurements/firestorm/ADDP_s.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ADDP_s.html)     1        -     -     1     u11-14

 ADDP (vector, 8B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/ADDP_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ADDP_v_8B.html)     1        -     -     1     u11-14

 ADDP (vector, 16B)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/ADDP_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ADDP_v_16B.html)     1        -     -     1     u11-14

 ADDP (vector, 4H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/ADDP_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ADDP_v_4H.html)     1        -     -     1     u11-14

 ADDP (vector, 8H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/ADDP_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ADDP_v_8H.html)     1        -     -     1     u11-14

 ADDP (vector, 2S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/ADDP_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ADDP_v_2S.html)     1        -     -     1     u11-14

 ADDP (vector, 4S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/ADDP_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ADDP_v_4S.html)     1        -     -     1     u11-14

 ADDP (vector, 2D)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/ADDP_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ADDP_v_2D.html)     1        -     -     1     u11-14

ADDV                                      3          0.25     1        -     -     1     u11-14

 ADDV (8B)                                [3](https://dougallj.github.io/applecpu/measurements/firestorm/ADDV_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ADDV_8B.html)     1        -     -     1     u11-14

 ADDV (16B)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/ADDV_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ADDV_16B.html)     1        -     -     1     u11-14

 ADDV (4H)                                [3](https://dougallj.github.io/applecpu/measurements/firestorm/ADDV_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ADDV_4H.html)     1        -     -     1     u11-14

 ADDV (8H)                                [3](https://dougallj.github.io/applecpu/measurements/firestorm/ADDV_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ADDV_8H.html)     1        -     -     1     u11-14

 ADDV (4S)                                [3](https://dougallj.github.io/applecpu/measurements/firestorm/ADDV_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ADDV_4S.html)     1        -     -     1     u11-14

AESD                                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/AESD.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/AESD.html)     1        -     -     1     u11-14

AESD + AESIMC                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/AESD_AESIMC.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/AESD_AESIMC.html)     2        -     -     1     u11-14

AESE                                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/AESE.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/AESE.html)     1        -     -     1     u11-14

AESE + AESMC                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/AESE_AESMC.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/AESE_AESMC.html)     2        -     -     1     u11-14

AESIMC                                    [2](https://dougallj.github.io/applecpu/measurements/firestorm/AESIMC.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/AESIMC.html)     1        -     -     1     u11-14

AESMC                                     [2](https://dougallj.github.io/applecpu/measurements/firestorm/AESMC.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/AESMC.html)     1        -     -     1     u11-14

AND                                       2          0.25     1        -     -     1     u11-14

 AND (vector, 8B)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/AND_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/AND_v_8B.html)     1        -     -     1     u11-14

 AND (vector, 16B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/AND_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/AND_v_16B.html)     1        -     -     1     u11-14

BCAX (vector, 16B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/BCAX_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/BCAX_v_16B.html)     1        -     -     1     u11-14

BIC                                       2          0.25     1        -     -     1     u11-14

 BIC (vector, immediate, 4H)              [2](https://dougallj.github.io/applecpu/measurements/firestorm/BIC_v_imm_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/BIC_v_imm_4H.html)     1        -     -     1     u11-14

 BIC (vector, immediate, 8H)              [2](https://dougallj.github.io/applecpu/measurements/firestorm/BIC_v_imm_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/BIC_v_imm_8H.html)     1        -     -     1     u11-14

 BIC (vector, immediate, 2S)              [2](https://dougallj.github.io/applecpu/measurements/firestorm/BIC_v_imm_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/BIC_v_imm_2S.html)     1        -     -     1     u11-14

 BIC (vector, immediate, 4S)              [2](https://dougallj.github.io/applecpu/measurements/firestorm/BIC_v_imm_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/BIC_v_imm_4S.html)     1        -     -     1     u11-14

 BIC (vector, register, 8B)               [2](https://dougallj.github.io/applecpu/measurements/firestorm/BIC_v_reg_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/BIC_v_reg_8B.html)     1        -     -     1     u11-14

 BIC (vector, register, 16B)              [2](https://dougallj.github.io/applecpu/measurements/firestorm/BIC_v_reg_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/BIC_v_reg_16B.html)     1        -     -     1     u11-14

BIF                                       2          0.25     1        -     -     1     u11-14

 BIF (vector, 8B)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/BIF_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/BIF_v_8B.html)     1        -     -     1     u11-14

 BIF (vector, 16B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/BIF_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/BIF_v_16B.html)     1        -     -     1     u11-14

BIT                                       2          0.25     1        -     -     1     u11-14

 BIT (vector, 8B)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/BIT_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/BIT_v_8B.html)     1        -     -     1     u11-14

 BIT (vector, 16B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/BIT_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/BIT_v_16B.html)     1        -     -     1     u11-14

BSL                                       2          0.25     1        -     -     1     u11-14

 BSL (vector, 8B)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/BSL_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/BSL_v_8B.html)     1        -     -     1     u11-14

 BSL (vector, 16B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/BSL_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/BSL_v_16B.html)     1        -     -     1     u11-14

CLS                                       2          0.25     1        -     -     1     u11-14

 CLS (vector, 8B)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/CLS_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CLS_v_8B.html)     1        -     -     1     u11-14

 CLS (vector, 16B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/CLS_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CLS_v_16B.html)     1        -     -     1     u11-14

 CLS (vector, 4H)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/CLS_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CLS_v_4H.html)     1        -     -     1     u11-14

 CLS (vector, 8H)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/CLS_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CLS_v_8H.html)     1        -     -     1     u11-14

 CLS (vector, 2S)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/CLS_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CLS_v_2S.html)     1        -     -     1     u11-14

 CLS (vector, 4S)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/CLS_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CLS_v_4S.html)     1        -     -     1     u11-14

CLZ                                       2          0.25     1        -     -     1     u11-14

 CLZ (vector, 8B)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/CLZ_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CLZ_v_8B.html)     1        -     -     1     u11-14

 CLZ (vector, 16B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/CLZ_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CLZ_v_16B.html)     1        -     -     1     u11-14

 CLZ (vector, 4H)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/CLZ_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CLZ_v_4H.html)     1        -     -     1     u11-14

 CLZ (vector, 8H)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/CLZ_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CLZ_v_8H.html)     1        -     -     1     u11-14

 CLZ (vector, 2S)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/CLZ_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CLZ_v_2S.html)     1        -     -     1     u11-14

 CLZ (vector, 4S)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/CLZ_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CLZ_v_4S.html)     1        -     -     1     u11-14

CMEQ                                      2          0.25     1        -     -     1     u11-14

 CMEQ (register, 8B)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_reg_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_reg_8B.html)     1        -     -     1     u11-14

 CMEQ (register, 16B)                     [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_reg_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_reg_16B.html)     1        -     -     1     u11-14

 CMEQ (register, 4H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_reg_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_reg_4H.html)     1        -     -     1     u11-14

 CMEQ (register, 8H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_reg_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_reg_8H.html)     1        -     -     1     u11-14

 CMEQ (register, 2S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_reg_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_reg_2S.html)     1        -     -     1     u11-14

 CMEQ (register, 4S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_reg_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_reg_4S.html)     1        -     -     1     u11-14

 CMEQ (register, 2D)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_reg_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_reg_2D.html)     1        -     -     1     u11-14

 CMEQ (register, D)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_reg_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_reg_D.html)     1        -     -     1     u11-14

 CMEQ (zero, 8B)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_zero_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_zero_8B.html)     1        -     -     1     u11-14

 CMEQ (zero, 16B)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_zero_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_zero_16B.html)     1        -     -     1     u11-14

 CMEQ (zero, 4H)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_zero_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_zero_4H.html)     1        -     -     1     u11-14

 CMEQ (zero, 8H)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_zero_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_zero_8H.html)     1        -     -     1     u11-14

 CMEQ (zero, 2S)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_zero_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_zero_2S.html)     1        -     -     1     u11-14

 CMEQ (zero, 4S)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_zero_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_zero_4S.html)     1        -     -     1     u11-14

 CMEQ (zero, 2D)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_zero_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_zero_2D.html)     1        -     -     1     u11-14

 CMEQ (zero, D)                           [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_zero_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMEQ_zero_D.html)     1        -     -     1     u11-14

CMGE                                      2          0.25     1        -     -     1     u11-14

 CMGE (register, 8B)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_reg_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_reg_8B.html)     1        -     -     1     u11-14

 CMGE (register, 16B)                     [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_reg_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_reg_16B.html)     1        -     -     1     u11-14

 CMGE (register, 4H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_reg_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_reg_4H.html)     1        -     -     1     u11-14

 CMGE (register, 8H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_reg_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_reg_8H.html)     1        -     -     1     u11-14

 CMGE (register, 2S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_reg_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_reg_2S.html)     1        -     -     1     u11-14

 CMGE (register, 4S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_reg_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_reg_4S.html)     1        -     -     1     u11-14

 CMGE (register, 2D)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_reg_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_reg_2D.html)     1        -     -     1     u11-14

 CMGE (register, D)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_reg_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_reg_D.html)     1        -     -     1     u11-14

 CMGE (zero, 8B)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_zero_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_zero_8B.html)     1        -     -     1     u11-14

 CMGE (zero, 16B)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_zero_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_zero_16B.html)     1        -     -     1     u11-14

 CMGE (zero, 4H)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_zero_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_zero_4H.html)     1        -     -     1     u11-14

 CMGE (zero, 8H)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_zero_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_zero_8H.html)     1        -     -     1     u11-14

 CMGE (zero, 2S)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_zero_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_zero_2S.html)     1        -     -     1     u11-14

 CMGE (zero, 4S)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_zero_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_zero_4S.html)     1        -     -     1     u11-14

 CMGE (zero, 2D)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_zero_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_zero_2D.html)     1        -     -     1     u11-14

 CMGE (zero, D)                           [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_zero_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGE_zero_D.html)     1        -     -     1     u11-14

CMGT                                      2          0.25     1        -     -     1     u11-14

 CMGT (register, 8B)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_reg_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_reg_8B.html)     1        -     -     1     u11-14

 CMGT (register, 16B)                     [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_reg_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_reg_16B.html)     1        -     -     1     u11-14

 CMGT (register, 4H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_reg_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_reg_4H.html)     1        -     -     1     u11-14

 CMGT (register, 8H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_reg_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_reg_8H.html)     1        -     -     1     u11-14

 CMGT (register, 2S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_reg_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_reg_2S.html)     1        -     -     1     u11-14

 CMGT (register, 4S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_reg_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_reg_4S.html)     1        -     -     1     u11-14

 CMGT (register, 2D)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_reg_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_reg_2D.html)     1        -     -     1     u11-14

 CMGT (register, D)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_reg_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_reg_D.html)     1        -     -     1     u11-14

 CMGT (zero, 8B)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_zero_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_zero_8B.html)     1        -     -     1     u11-14

 CMGT (zero, 16B)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_zero_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_zero_16B.html)     1        -     -     1     u11-14

 CMGT (zero, 4H)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_zero_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_zero_4H.html)     1        -     -     1     u11-14

 CMGT (zero, 8H)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_zero_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_zero_8H.html)     1        -     -     1     u11-14

 CMGT (zero, 2S)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_zero_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_zero_2S.html)     1        -     -     1     u11-14

 CMGT (zero, 4S)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_zero_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_zero_4S.html)     1        -     -     1     u11-14

 CMGT (zero, 2D)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_zero_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_zero_2D.html)     1        -     -     1     u11-14

 CMGT (zero, D)                           [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_zero_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMGT_zero_D.html)     1        -     -     1     u11-14

CMHI                                      2          0.25     1        -     -     1     u11-14

 CMHI (register, 8B)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMHI_reg_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMHI_reg_8B.html)     1        -     -     1     u11-14

 CMHI (register, 16B)                     [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMHI_reg_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMHI_reg_16B.html)     1        -     -     1     u11-14

 CMHI (register, 4H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMHI_reg_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMHI_reg_4H.html)     1        -     -     1     u11-14

 CMHI (register, 8H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMHI_reg_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMHI_reg_8H.html)     1        -     -     1     u11-14

 CMHI (register, 2S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMHI_reg_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMHI_reg_2S.html)     1        -     -     1     u11-14

 CMHI (register, 4S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMHI_reg_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMHI_reg_4S.html)     1        -     -     1     u11-14

 CMHI (register, 2D)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMHI_reg_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMHI_reg_2D.html)     1        -     -     1     u11-14

 CMHI (register, D)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMHI_reg_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMHI_reg_D.html)     1        -     -     1     u11-14

CMHS                                      2          0.25     1        -     -     1     u11-14

 CMHS (register, 8B)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMHS_reg_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMHS_reg_8B.html)     1        -     -     1     u11-14

 CMHS (register, 16B)                     [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMHS_reg_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMHS_reg_16B.html)     1        -     -     1     u11-14

 CMHS (register, 4H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMHS_reg_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMHS_reg_4H.html)     1        -     -     1     u11-14

 CMHS (register, 8H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMHS_reg_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMHS_reg_8H.html)     1        -     -     1     u11-14

 CMHS (register, 2S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMHS_reg_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMHS_reg_2S.html)     1        -     -     1     u11-14

 CMHS (register, 4S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMHS_reg_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMHS_reg_4S.html)     1        -     -     1     u11-14

 CMHS (register, 2D)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMHS_reg_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMHS_reg_2D.html)     1        -     -     1     u11-14

 CMHS (register, D)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMHS_reg_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMHS_reg_D.html)     1        -     -     1     u11-14

CMLE                                      2          0.25     1        -     -     1     u11-14

 CMLE (zero, 8B)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMLE_zero_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMLE_zero_8B.html)     1        -     -     1     u11-14

 CMLE (zero, 16B)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMLE_zero_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMLE_zero_16B.html)     1        -     -     1     u11-14

 CMLE (zero, 4H)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMLE_zero_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMLE_zero_4H.html)     1        -     -     1     u11-14

 CMLE (zero, 8H)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMLE_zero_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMLE_zero_8H.html)     1        -     -     1     u11-14

 CMLE (zero, 2S)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMLE_zero_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMLE_zero_2S.html)     1        -     -     1     u11-14

 CMLE (zero, 4S)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMLE_zero_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMLE_zero_4S.html)     1        -     -     1     u11-14

 CMLE (zero, 2D)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMLE_zero_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMLE_zero_2D.html)     1        -     -     1     u11-14

 CMLE (zero, D)                           [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMLE_zero_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMLE_zero_D.html)     1        -     -     1     u11-14

CMLT                                      2          0.25     1        -     -     1     u11-14

 CMLT (zero, 8B)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMLT_zero_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMLT_zero_8B.html)     1        -     -     1     u11-14

 CMLT (zero, 16B)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMLT_zero_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMLT_zero_16B.html)     1        -     -     1     u11-14

 CMLT (zero, 4H)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMLT_zero_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMLT_zero_4H.html)     1        -     -     1     u11-14

 CMLT (zero, 8H)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMLT_zero_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMLT_zero_8H.html)     1        -     -     1     u11-14

 CMLT (zero, 2S)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMLT_zero_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMLT_zero_2S.html)     1        -     -     1     u11-14

 CMLT (zero, 4S)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMLT_zero_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMLT_zero_4S.html)     1        -     -     1     u11-14

 CMLT (zero, 2D)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMLT_zero_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMLT_zero_2D.html)     1        -     -     1     u11-14

 CMLT (zero, D)                           [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMLT_zero_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMLT_zero_D.html)     1        -     -     1     u11-14

CMTST                                     2          0.25     1        -     -     1     u11-14

 CMTST (register, 8B)                     [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMTST_reg_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMTST_reg_8B.html)     1        -     -     1     u11-14

 CMTST (register, 16B)                    [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMTST_reg_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMTST_reg_16B.html)     1        -     -     1     u11-14

 CMTST (register, 4H)                     [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMTST_reg_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMTST_reg_4H.html)     1        -     -     1     u11-14

 CMTST (register, 8H)                     [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMTST_reg_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMTST_reg_8H.html)     1        -     -     1     u11-14

 CMTST (register, 2S)                     [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMTST_reg_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMTST_reg_2S.html)     1        -     -     1     u11-14

 CMTST (register, 4S)                     [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMTST_reg_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMTST_reg_4S.html)     1        -     -     1     u11-14

 CMTST (register, 2D)                     [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMTST_reg_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMTST_reg_2D.html)     1        -     -     1     u11-14

 CMTST (register, D)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/CMTST_reg_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CMTST_reg_D.html)     1        -     -     1     u11-14

CNT                                       2          0.25     1        -     -     1     u11-14

 CNT (8B)                                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/CNT_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CNT_8B.html)     1        -     -     1     u11-14

 CNT (16B)                                [2](https://dougallj.github.io/applecpu/measurements/firestorm/CNT_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/CNT_16B.html)     1        -     -     1     u11-14

DUP                                       2          0.25     1        -     -     1     u11-14

 DUP (element, vector, 8B)                [2](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_el_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_el_v_8B.html)     1        -     -     1     u11-14

 DUP (element, vector, 16B)               [2](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_el_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_el_v_16B.html)     1        -     -     1     u11-14

 DUP (element, vector, 4H)                [2](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_el_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_el_v_4H.html)     1        -     -     1     u11-14

 DUP (element, vector, 8H)                [2](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_el_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_el_v_8H.html)     1        -     -     1     u11-14

 DUP (element, vector, 2S)                [2](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_el_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_el_v_2S.html)     1        -     -     1     u11-14

 DUP (element, vector, 4S)                [2](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_el_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_el_v_4S.html)     1        -     -     1     u11-14

 DUP (element, vector, 2D)                [2](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_el_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_el_v_2D.html)     1        -     -     1     u11-14

 DUP (element, scalar, B)                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_el_s_B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_el_s_B.html)     1        -     -     1     u11-14

 DUP (element, scalar, H)                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_el_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_el_s_H.html)     1        -     -     1     u11-14

 DUP (element, scalar, S)                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_el_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_el_s_S.html)     1        -     -     1     u11-14

 DUP (element, scalar, D)                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_el_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_el_s_D.html)     1        -     -     1     u11-14

DUP (from gpr)                            ≤12        0.333    2        -     1     1     u8-10, u11-14?

 DUP (general, 8B)                        [≤12](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_general_8B.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_general_8B.html)    2        -     1     1     u8-10, u11-14?

 DUP (general, 16B)                       [≤12](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_general_16B.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_general_16B.html)    2        -     1     1     u8-10, u11-14?

 DUP (general, 4H)                        [≤12](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_general_4H.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_general_4H.html)    2        -     1     1     u8-10, u11-14?

 DUP (general, 8H)                        [≤12](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_general_8H.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_general_8H.html)    2        -     1     1     u8-10, u11-14?

 DUP (general, 2S)                        [≤12](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_general_2S.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_general_2S.html)    2        -     1     1     u8-10, u11-14?

 DUP (general, 4S)                        [≤12](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_general_4S.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_general_4S.html)    2        -     1     1     u8-10, u11-14?

 DUP (general, 2D)                        [≤12](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_general_2D.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/DUP_general_2D.html)    2        -     1     1     u8-10, u11-14?

EOR                                       2          0.25     1        -     -     1     u11-14

 EOR (vector, 8B)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/EOR_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/EOR_v_8B.html)     1        -     -     1     u11-14

 EOR (vector, 16B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/EOR_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/EOR_v_16B.html)     1        -     -     1     u11-14

EOR3 (vector, 16B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/EOR3_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/EOR3_v_16B.html)     1        -     -     1     u11-14

EXT                                       2          0.25     1        -     -     1     u11-14

 EXT (vector, 8B)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/EXT_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/EXT_v_8B.html)     1        -     -     1     u11-14

 EXT (vector, 16B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/EXT_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/EXT_v_16B.html)     1        -     -     1     u11-14

FABD                                      3          0.25     1        -     -     1     u11-14

 FABD (vector, 4H)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/FABD_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FABD_v_4H.html)     1        -     -     1     u11-14

 FABD (vector, 8H)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/FABD_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FABD_v_8H.html)     1        -     -     1     u11-14

 FABD (vector, 2S)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/FABD_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FABD_v_2S.html)     1        -     -     1     u11-14

 FABD (vector, 4S)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/FABD_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FABD_v_4S.html)     1        -     -     1     u11-14

 FABD (vector, 2D)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/FABD_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FABD_v_2D.html)     1        -     -     1     u11-14

 FABD (scalar, H)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/FABD_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FABD_s_H.html)     1        -     -     1     u11-14

 FABD (scalar, S)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/FABD_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FABD_s_S.html)     1        -     -     1     u11-14

 FABD (scalar, D)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/FABD_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FABD_s_D.html)     1        -     -     1     u11-14

FABS                                      2          0.25     1        -     -     1     u11-14

 FABS (scalar, H)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/FABS_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FABS_s_H.html)     1        -     -     1     u11-14

 FABS (scalar, S)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/FABS_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FABS_s_S.html)     1        -     -     1     u11-14

 FABS (scalar, D)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/FABS_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FABS_s_D.html)     1        -     -     1     u11-14

 FABS (vector, 4H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FABS_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FABS_v_4H.html)     1        -     -     1     u11-14

 FABS (vector, 8H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FABS_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FABS_v_8H.html)     1        -     -     1     u11-14

 FABS (vector, 2S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FABS_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FABS_v_2S.html)     1        -     -     1     u11-14

 FABS (vector, 4S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FABS_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FABS_v_4S.html)     1        -     -     1     u11-14

 FABS (vector, 2D)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FABS_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FABS_v_2D.html)     1        -     -     1     u11-14

FACGE                                     2          0.25     1        -     -     1     u11-14

 FACGE (vector, 4H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FACGE_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FACGE_v_4H.html)     1        -     -     1     u11-14

 FACGE (vector, 8H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FACGE_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FACGE_v_8H.html)     1        -     -     1     u11-14

 FACGE (vector, 2S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FACGE_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FACGE_v_2S.html)     1        -     -     1     u11-14

 FACGE (vector, 4S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FACGE_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FACGE_v_4S.html)     1        -     -     1     u11-14

 FACGE (vector, 2D)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FACGE_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FACGE_v_2D.html)     1        -     -     1     u11-14

 FACGE (scalar, H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FACGE_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FACGE_s_H.html)     1        -     -     1     u11-14

 FACGE (scalar, S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FACGE_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FACGE_s_S.html)     1        -     -     1     u11-14

 FACGE (scalar, D)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FACGE_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FACGE_s_D.html)     1        -     -     1     u11-14

FACGT                                     2          0.25     1        -     -     1     u11-14

 FACGT (vector, 4H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FACGT_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FACGT_v_4H.html)     1        -     -     1     u11-14

 FACGT (vector, 8H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FACGT_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FACGT_v_8H.html)     1        -     -     1     u11-14

 FACGT (vector, 2S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FACGT_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FACGT_v_2S.html)     1        -     -     1     u11-14

 FACGT (vector, 4S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FACGT_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FACGT_v_4S.html)     1        -     -     1     u11-14

 FACGT (vector, 2D)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FACGT_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FACGT_v_2D.html)     1        -     -     1     u11-14

 FACGT (scalar, H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FACGT_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FACGT_s_H.html)     1        -     -     1     u11-14

 FACGT (scalar, S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FACGT_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FACGT_s_S.html)     1        -     -     1     u11-14

 FACGT (scalar, D)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FACGT_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FACGT_s_D.html)     1        -     -     1     u11-14

FADD                                      3          0.25     1        -     -     1     u11-14

 FADD (vector, 4H)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/FADD_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FADD_v_4H.html)     1        -     -     1     u11-14

 FADD (vector, 8H)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/FADD_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FADD_v_8H.html)     1        -     -     1     u11-14

 FADD (vector, 2S)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/FADD_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FADD_v_2S.html)     1        -     -     1     u11-14

 FADD (vector, 4S)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/FADD_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FADD_v_4S.html)     1        -     -     1     u11-14

 FADD (vector, 2D)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/FADD_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FADD_v_2D.html)     1        -     -     1     u11-14

 FADD (scalar, H)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/FADD_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FADD_s_H.html)     1        -     -     1     u11-14

 FADD (scalar, S)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/FADD_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FADD_s_S.html)     1        -     -     1     u11-14

 FADD (scalar, D)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/FADD_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FADD_s_D.html)     1        -     -     1     u11-14

FADDP                                     3          0.25     1        -     -     1     u11-14

 FADDP (scalar, H)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/FADDP_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FADDP_s_H.html)     1        -     -     1     u11-14

 FADDP (scalar, S)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/FADDP_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FADDP_s_S.html)     1        -     -     1     u11-14

 FADDP (scalar, D)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/FADDP_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FADDP_s_D.html)     1        -     -     1     u11-14

 FADDP (vector, 4H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FADDP_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FADDP_v_4H.html)     1        -     -     1     u11-14

 FADDP (vector, 8H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FADDP_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FADDP_v_8H.html)     1        -     -     1     u11-14

 FADDP (vector, 2S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FADDP_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FADDP_v_2S.html)     1        -     -     1     u11-14

 FADDP (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FADDP_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FADDP_v_4S.html)     1        -     -     1     u11-14

 FADDP (vector, 2D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FADDP_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FADDP_v_2D.html)     1        -     -     1     u11-14

FCADD                                     3          0.25     1        -     -     1     u11-14

 FCADD (vector, 4H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCADD_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCADD_v_4H.html)     1        -     -     1     u11-14

 FCADD (vector, 8H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCADD_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCADD_v_8H.html)     1        -     -     1     u11-14

 FCADD (vector, 2S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCADD_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCADD_v_2S.html)     1        -     -     1     u11-14

 FCADD (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCADD_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCADD_v_4S.html)     1        -     -     1     u11-14

 FCADD (vector, 2D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCADD_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCADD_v_2D.html)     1        -     -     1     u11-14

FCCMP                                     2          1        1        -     -     1     u14

 FCCMP (scalar, H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCCMP_s_H.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FCCMP_s_H.html)        1        -     -     1     u14

 FCCMP (scalar, S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCCMP_s_S.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FCCMP_s_S.html)        1        -     -     1     u14

 FCCMP (scalar, D)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCCMP_s_D.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FCCMP_s_D.html)        1        -     -     1     u14

FCCMPE                                    2          1        1        -     -     1     u14

 FCCMPE (scalar, H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCCMPE_s_H.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FCCMPE_s_H.html)        1        -     -     1     u14

 FCCMPE (scalar, S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCCMPE_s_S.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FCCMPE_s_S.html)        1        -     -     1     u14

 FCCMPE (scalar, D)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCCMPE_s_D.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FCCMPE_s_D.html)        1        -     -     1     u14

FCMEQ                                     2          0.25     1        -     -     1     u11-14

 FCMEQ (vector, 4H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_v_4H.html)     1        -     -     1     u11-14

 FCMEQ (vector, 8H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_v_8H.html)     1        -     -     1     u11-14

 FCMEQ (vector, 2S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_v_2S.html)     1        -     -     1     u11-14

 FCMEQ (vector, 4S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_v_4S.html)     1        -     -     1     u11-14

 FCMEQ (vector, 2D)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_v_2D.html)     1        -     -     1     u11-14

 FCMEQ (scalar, H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_s_H.html)     1        -     -     1     u11-14

 FCMEQ (scalar, S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_s_S.html)     1        -     -     1     u11-14

 FCMEQ (scalar, D)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_s_D.html)     1        -     -     1     u11-14

 FCMEQ (vector, zero, 4H)                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_v_zero_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_v_zero_4H.html)     1        -     -     1     u11-14

 FCMEQ (vector, zero, 8H)                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_v_zero_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_v_zero_8H.html)     1        -     -     1     u11-14

 FCMEQ (vector, zero, 2S)                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_v_zero_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_v_zero_2S.html)     1        -     -     1     u11-14

 FCMEQ (vector, zero, 4S)                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_v_zero_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_v_zero_4S.html)     1        -     -     1     u11-14

 FCMEQ (vector, zero, 2D)                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_v_zero_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_v_zero_2D.html)     1        -     -     1     u11-14

 FCMEQ (scalar, zero, H)                  [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_s_zero_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_s_zero_H.html)     1        -     -     1     u11-14

 FCMEQ (scalar, zero, S)                  [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_s_zero_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_s_zero_S.html)     1        -     -     1     u11-14

 FCMEQ (scalar, zero, D)                  [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_s_zero_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMEQ_s_zero_D.html)     1        -     -     1     u11-14

FCMGE                                     2          0.25     1        -     -     1     u11-14

 FCMGE (vector, 4H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_v_4H.html)     1        -     -     1     u11-14

 FCMGE (vector, 8H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_v_8H.html)     1        -     -     1     u11-14

 FCMGE (vector, 2S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_v_2S.html)     1        -     -     1     u11-14

 FCMGE (vector, 4S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_v_4S.html)     1        -     -     1     u11-14

 FCMGE (vector, 2D)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_v_2D.html)     1        -     -     1     u11-14

 FCMGE (scalar, H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_s_H.html)     1        -     -     1     u11-14

 FCMGE (scalar, S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_s_S.html)     1        -     -     1     u11-14

 FCMGE (scalar, D)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_s_D.html)     1        -     -     1     u11-14

 FCMGE (vector, zero, 4H)                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_v_zero_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_v_zero_4H.html)     1        -     -     1     u11-14

 FCMGE (vector, zero, 8H)                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_v_zero_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_v_zero_8H.html)     1        -     -     1     u11-14

 FCMGE (vector, zero, 2S)                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_v_zero_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_v_zero_2S.html)     1        -     -     1     u11-14

 FCMGE (vector, zero, 4S)                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_v_zero_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_v_zero_4S.html)     1        -     -     1     u11-14

 FCMGE (vector, zero, 2D)                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_v_zero_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_v_zero_2D.html)     1        -     -     1     u11-14

 FCMGE (scalar, zero, H)                  [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_s_zero_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_s_zero_H.html)     1        -     -     1     u11-14

 FCMGE (scalar, zero, S)                  [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_s_zero_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_s_zero_S.html)     1        -     -     1     u11-14

 FCMGE (scalar, zero, D)                  [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_s_zero_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGE_s_zero_D.html)     1        -     -     1     u11-14

FCMGT                                     2          0.25     1        -     -     1     u11-14

 FCMGT (vector, 4H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_v_4H.html)     1        -     -     1     u11-14

 FCMGT (vector, 8H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_v_8H.html)     1        -     -     1     u11-14

 FCMGT (vector, 2S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_v_2S.html)     1        -     -     1     u11-14

 FCMGT (vector, 4S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_v_4S.html)     1        -     -     1     u11-14

 FCMGT (vector, 2D)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_v_2D.html)     1        -     -     1     u11-14

 FCMGT (scalar, H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_s_H.html)     1        -     -     1     u11-14

 FCMGT (scalar, S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_s_S.html)     1        -     -     1     u11-14

 FCMGT (scalar, D)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_s_D.html)     1        -     -     1     u11-14

 FCMGT (vector, zero, 4H)                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_v_zero_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_v_zero_4H.html)     1        -     -     1     u11-14

 FCMGT (vector, zero, 8H)                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_v_zero_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_v_zero_8H.html)     1        -     -     1     u11-14

 FCMGT (vector, zero, 2S)                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_v_zero_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_v_zero_2S.html)     1        -     -     1     u11-14

 FCMGT (vector, zero, 4S)                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_v_zero_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_v_zero_4S.html)     1        -     -     1     u11-14

 FCMGT (vector, zero, 2D)                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_v_zero_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_v_zero_2D.html)     1        -     -     1     u11-14

 FCMGT (scalar, zero, H)                  [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_s_zero_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_s_zero_H.html)     1        -     -     1     u11-14

 FCMGT (scalar, zero, S)                  [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_s_zero_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_s_zero_S.html)     1        -     -     1     u11-14

 FCMGT (scalar, zero, D)                  [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_s_zero_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMGT_s_zero_D.html)     1        -     -     1     u11-14

FCMLA                                     4          0.25     1        -     -     1     u11-14

 FCMLA (vector, 4H)                       [4](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLA_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLA_v_4H.html)     1        -     -     1     u11-14

 FCMLA (vector, 8H)                       [4](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLA_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLA_v_8H.html)     1        -     -     1     u11-14

 FCMLA (vector, 2S)                       [4](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLA_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLA_v_2S.html)     1        -     -     1     u11-14

 FCMLA (vector, 4S)                       [4](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLA_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLA_v_4S.html)     1        -     -     1     u11-14

 FCMLA (vector, 2D)                       [4](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLA_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLA_v_2D.html)     1        -     -     1     u11-14

 FCMLA (vector, by element, 4H)           [4](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLA_v_by_el_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLA_v_by_el_4H.html)     1        -     -     1     u11-14

 FCMLA (vector, by element, 8H)           [4](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLA_v_by_el_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLA_v_by_el_8H.html)     1        -     -     1     u11-14

 FCMLA (vector, by element, 4S)           [4](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLA_v_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLA_v_by_el_4S.html)     1        -     -     1     u11-14

FCMLE                                     2          0.25     1        -     -     1     u11-14

 FCMLE (vector, zero, 4H)                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLE_v_zero_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLE_v_zero_4H.html)     1        -     -     1     u11-14

 FCMLE (vector, zero, 8H)                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLE_v_zero_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLE_v_zero_8H.html)     1        -     -     1     u11-14

 FCMLE (vector, zero, 2S)                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLE_v_zero_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLE_v_zero_2S.html)     1        -     -     1     u11-14

 FCMLE (vector, zero, 4S)                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLE_v_zero_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLE_v_zero_4S.html)     1        -     -     1     u11-14

 FCMLE (vector, zero, 2D)                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLE_v_zero_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLE_v_zero_2D.html)     1        -     -     1     u11-14

 FCMLE (scalar, zero, H)                  [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLE_s_zero_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLE_s_zero_H.html)     1        -     -     1     u11-14

 FCMLE (scalar, zero, S)                  [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLE_s_zero_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLE_s_zero_S.html)     1        -     -     1     u11-14

 FCMLE (scalar, zero, D)                  [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLE_s_zero_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLE_s_zero_D.html)     1        -     -     1     u11-14

FCMLT                                     2          0.25     1        -     -     1     u11-14

 FCMLT (vector, zero, 4H)                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLT_v_zero_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLT_v_zero_4H.html)     1        -     -     1     u11-14

 FCMLT (vector, zero, 8H)                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLT_v_zero_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLT_v_zero_8H.html)     1        -     -     1     u11-14

 FCMLT (vector, zero, 2S)                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLT_v_zero_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLT_v_zero_2S.html)     1        -     -     1     u11-14

 FCMLT (vector, zero, 4S)                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLT_v_zero_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLT_v_zero_4S.html)     1        -     -     1     u11-14

 FCMLT (vector, zero, 2D)                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLT_v_zero_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLT_v_zero_2D.html)     1        -     -     1     u11-14

 FCMLT (scalar, zero, H)                  [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLT_s_zero_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLT_s_zero_H.html)     1        -     -     1     u11-14

 FCMLT (scalar, zero, S)                  [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLT_s_zero_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLT_s_zero_S.html)     1        -     -     1     u11-14

 FCMLT (scalar, zero, D)                  [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLT_s_zero_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCMLT_s_zero_D.html)     1        -     -     1     u11-14

FCMP                                      2          1        1        -     -     1     u14

 FCMP (scalar, H)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMP_s_H.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FCMP_s_H.html)        1        -     -     1     u14

 FCMP (scalar, S)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMP_s_S.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FCMP_s_S.html)        1        -     -     1     u14

 FCMP (scalar, D)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMP_s_D.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FCMP_s_D.html)        1        -     -     1     u14

FCMPE                                     2          1        1        -     -     1     u14

 FCMPE (scalar, H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMPE_s_H.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FCMPE_s_H.html)        1        -     -     1     u14

 FCMPE (scalar, S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMPE_s_S.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FCMPE_s_S.html)        1        -     -     1     u14

 FCMPE (scalar, D)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCMPE_s_D.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FCMPE_s_D.html)        1        -     -     1     u14

FCSEL                                     2          0.5      1        -     -     1     u13/14

 FCSEL (scalar, H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCSEL_s_H.html)          [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCSEL_s_H.html)      1        -     -     1     u13/14

 FCSEL (scalar, S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCSEL_s_S.html)          [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCSEL_s_S.html)      1        -     -     1     u13/14

 FCSEL (scalar, D)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FCSEL_s_D.html)          [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCSEL_s_D.html)      1        -     -     1     u13/14

FCVT                                      3          0.25     1        -     -     1     u11-14

 FCVT (H to S)                            [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVT_H_to_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVT_H_to_S.html)     1        -     -     1     u11-14

 FCVT (H to D)                            [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVT_H_to_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVT_H_to_D.html)     1        -     -     1     u11-14

 FCVT (S to H)                            [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVT_S_to_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVT_S_to_H.html)     1        -     -     1     u11-14

 FCVT (S to D)                            [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVT_S_to_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVT_S_to_D.html)     1        -     -     1     u11-14

 FCVT (D to H)                            [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVT_D_to_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVT_D_to_H.html)     1        -     -     1     u11-14

 FCVT (D to S)                            [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVT_D_to_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVT_D_to_S.html)     1        -     -     1     u11-14

FCVTAS (to gpr)                           ≤13        0.5      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTAS (scalar, H to W)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAS_s_H_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAS_s_H_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTAS (scalar, H to X)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAS_s_H_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAS_s_H_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTAS (scalar, S to W)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAS_s_S_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAS_s_S_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTAS (scalar, S to X)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAS_s_S_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAS_s_S_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTAS (scalar, D to W)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAS_s_D_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAS_s_D_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTAS (scalar, D to X)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAS_s_D_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAS_s_D_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

FCVTAS                                    3          0.25     1        -     -     1     u11-14

 FCVTAS (scalar, H to H)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAS_s_H_to_H_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAS_s_H_to_H_1.html)     1        -     -     1     u11-14

 FCVTAS (scalar, S to S)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAS_s_S_to_S_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAS_s_S_to_S_1.html)     1        -     -     1     u11-14

 FCVTAS (scalar, D to D)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAS_s_D_to_D_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAS_s_D_to_D_1.html)     1        -     -     1     u11-14

 FCVTAS (vector, 4H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAS_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAS_v_4H.html)     1        -     -     1     u11-14

 FCVTAS (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAS_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAS_v_8H.html)     1        -     -     1     u11-14

 FCVTAS (vector, 2S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAS_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAS_v_2S.html)     1        -     -     1     u11-14

 FCVTAS (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAS_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAS_v_4S.html)     1        -     -     1     u11-14

 FCVTAS (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAS_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAS_v_2D.html)     1        -     -     1     u11-14

FCVTAU (to gpr)                           ≤13        0.5      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTAU (scalar, H to W)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAU_s_H_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAU_s_H_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTAU (scalar, H to X)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAU_s_H_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAU_s_H_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTAU (scalar, S to W)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAU_s_S_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAU_s_S_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTAU (scalar, S to X)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAU_s_S_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAU_s_S_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTAU (scalar, D to W)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAU_s_D_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAU_s_D_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTAU (scalar, D to X)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAU_s_D_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAU_s_D_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

FCVTAU                                    3          0.25     1        -     -     1     u11-14

 FCVTAU (scalar, H to H)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAU_s_H_to_H_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAU_s_H_to_H_1.html)     1        -     -     1     u11-14

 FCVTAU (scalar, S to S)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAU_s_S_to_S_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAU_s_S_to_S_1.html)     1        -     -     1     u11-14

 FCVTAU (scalar, D to D)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAU_s_D_to_D_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAU_s_D_to_D_1.html)     1        -     -     1     u11-14

 FCVTAU (vector, 4H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAU_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAU_v_4H.html)     1        -     -     1     u11-14

 FCVTAU (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAU_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAU_v_8H.html)     1        -     -     1     u11-14

 FCVTAU (vector, 2S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAU_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAU_v_2S.html)     1        -     -     1     u11-14

 FCVTAU (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAU_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAU_v_4S.html)     1        -     -     1     u11-14

 FCVTAU (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAU_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTAU_v_2D.html)     1        -     -     1     u11-14

FCVTL                                     3          0.25     1        -     -     1     u11-14

 FCVTL (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTL_v_4S.html)     1        -     -     1     u11-14

 FCVTL (vector, 2D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTL_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTL_v_2D.html)     1        -     -     1     u11-14

FCVTL2                                    3          0.25     1        -     -     1     u11-14

 FCVTL2 (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTL2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTL2_v_4S.html)     1        -     -     1     u11-14

 FCVTL2 (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTL2_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTL2_v_2D.html)     1        -     -     1     u11-14

FCVTMS (to gpr)                           ≤13        0.5      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTMS (scalar, H to W)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMS_s_H_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMS_s_H_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTMS (scalar, H to X)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMS_s_H_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMS_s_H_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTMS (scalar, S to W)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMS_s_S_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMS_s_S_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTMS (scalar, S to X)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMS_s_S_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMS_s_S_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTMS (scalar, D to W)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMS_s_D_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMS_s_D_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTMS (scalar, D to X)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMS_s_D_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMS_s_D_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

FCVTMS                                    3          0.25     1        -     -     1     u11-14

 FCVTMS (scalar, H to H)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMS_s_H_to_H_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMS_s_H_to_H_1.html)     1        -     -     1     u11-14

 FCVTMS (scalar, S to S)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMS_s_S_to_S_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMS_s_S_to_S_1.html)     1        -     -     1     u11-14

 FCVTMS (scalar, D to D)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMS_s_D_to_D_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMS_s_D_to_D_1.html)     1        -     -     1     u11-14

 FCVTMS (vector, 4H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMS_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMS_v_4H.html)     1        -     -     1     u11-14

 FCVTMS (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMS_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMS_v_8H.html)     1        -     -     1     u11-14

 FCVTMS (vector, 2S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMS_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMS_v_2S.html)     1        -     -     1     u11-14

 FCVTMS (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMS_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMS_v_4S.html)     1        -     -     1     u11-14

 FCVTMS (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMS_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMS_v_2D.html)     1        -     -     1     u11-14

FCVTMU (to gpr)                           ≤13        0.5      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTMU (scalar, H to W)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMU_s_H_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMU_s_H_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTMU (scalar, H to X)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMU_s_H_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMU_s_H_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTMU (scalar, S to W)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMU_s_S_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMU_s_S_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTMU (scalar, S to X)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMU_s_S_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMU_s_S_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTMU (scalar, D to W)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMU_s_D_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMU_s_D_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTMU (scalar, D to X)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMU_s_D_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMU_s_D_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

FCVTMU                                    3          0.25     1        -     -     1     u11-14

 FCVTMU (scalar, H to H)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMU_s_H_to_H_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMU_s_H_to_H_1.html)     1        -     -     1     u11-14

 FCVTMU (scalar, S to S)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMU_s_S_to_S_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMU_s_S_to_S_1.html)     1        -     -     1     u11-14

 FCVTMU (scalar, D to D)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMU_s_D_to_D_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMU_s_D_to_D_1.html)     1        -     -     1     u11-14

 FCVTMU (vector, 4H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMU_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMU_v_4H.html)     1        -     -     1     u11-14

 FCVTMU (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMU_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMU_v_8H.html)     1        -     -     1     u11-14

 FCVTMU (vector, 2S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMU_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMU_v_2S.html)     1        -     -     1     u11-14

 FCVTMU (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMU_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMU_v_4S.html)     1        -     -     1     u11-14

 FCVTMU (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMU_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTMU_v_2D.html)     1        -     -     1     u11-14

FCVTN                                     3          0.25     1        -     -     1     u11-14

 FCVTN (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTN_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTN_v_4S.html)     1        -     -     1     u11-14

 FCVTN (vector, 2D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTN_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTN_v_2D.html)     1        -     -     1     u11-14

FCVTN2                                    3          0.25     1        -     -     1     u11-14

 FCVTN2 (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTN2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTN2_v_4S.html)     1        -     -     1     u11-14

 FCVTN2 (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTN2_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTN2_v_2D.html)     1        -     -     1     u11-14

FCVTNS (to gpr)                           ≤13        0.5      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTNS (scalar, H to W)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNS_s_H_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNS_s_H_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTNS (scalar, H to X)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNS_s_H_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNS_s_H_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTNS (scalar, S to W)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNS_s_S_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNS_s_S_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTNS (scalar, S to X)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNS_s_S_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNS_s_S_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTNS (scalar, D to W)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNS_s_D_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNS_s_D_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTNS (scalar, D to X)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNS_s_D_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNS_s_D_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

FCVTNS                                    3          0.25     1        -     -     1     u11-14

 FCVTNS (scalar, H to H)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNS_s_H_to_H_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNS_s_H_to_H_1.html)     1        -     -     1     u11-14

 FCVTNS (scalar, S to S)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNS_s_S_to_S_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNS_s_S_to_S_1.html)     1        -     -     1     u11-14

 FCVTNS (scalar, D to D)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNS_s_D_to_D_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNS_s_D_to_D_1.html)     1        -     -     1     u11-14

 FCVTNS (vector, 4H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNS_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNS_v_4H.html)     1        -     -     1     u11-14

 FCVTNS (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNS_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNS_v_8H.html)     1        -     -     1     u11-14

 FCVTNS (vector, 2S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNS_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNS_v_2S.html)     1        -     -     1     u11-14

 FCVTNS (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNS_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNS_v_4S.html)     1        -     -     1     u11-14

 FCVTNS (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNS_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNS_v_2D.html)     1        -     -     1     u11-14

FCVTNU (to gpr)                           ≤13        0.5      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTNU (scalar, H to W)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNU_s_H_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNU_s_H_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTNU (scalar, H to X)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNU_s_H_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNU_s_H_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTNU (scalar, S to W)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNU_s_S_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNU_s_S_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTNU (scalar, S to X)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNU_s_S_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNU_s_S_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTNU (scalar, D to W)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNU_s_D_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNU_s_D_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTNU (scalar, D to X)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNU_s_D_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNU_s_D_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

FCVTNU                                    3          0.25     1        -     -     1     u11-14

 FCVTNU (scalar, H to H)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNU_s_H_to_H_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNU_s_H_to_H_1.html)     1        -     -     1     u11-14

 FCVTNU (scalar, S to S)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNU_s_S_to_S_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNU_s_S_to_S_1.html)     1        -     -     1     u11-14

 FCVTNU (scalar, D to D)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNU_s_D_to_D_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNU_s_D_to_D_1.html)     1        -     -     1     u11-14

 FCVTNU (vector, 4H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNU_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNU_v_4H.html)     1        -     -     1     u11-14

 FCVTNU (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNU_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNU_v_8H.html)     1        -     -     1     u11-14

 FCVTNU (vector, 2S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNU_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNU_v_2S.html)     1        -     -     1     u11-14

 FCVTNU (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNU_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNU_v_4S.html)     1        -     -     1     u11-14

 FCVTNU (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNU_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTNU_v_2D.html)     1        -     -     1     u11-14

FCVTPS (to gpr)                           ≤13        0.5      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTPS (scalar, H to W)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPS_s_H_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPS_s_H_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTPS (scalar, H to X)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPS_s_H_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPS_s_H_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTPS (scalar, S to W)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPS_s_S_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPS_s_S_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTPS (scalar, S to X)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPS_s_S_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPS_s_S_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTPS (scalar, D to W)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPS_s_D_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPS_s_D_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTPS (scalar, D to X)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPS_s_D_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPS_s_D_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

FCVTPS                                    3          0.25     1        -     -     1     u11-14

 FCVTPS (scalar, H to H)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPS_s_H_to_H_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPS_s_H_to_H_1.html)     1        -     -     1     u11-14

 FCVTPS (scalar, S to S)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPS_s_S_to_S_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPS_s_S_to_S_1.html)     1        -     -     1     u11-14

 FCVTPS (scalar, D to D)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPS_s_D_to_D_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPS_s_D_to_D_1.html)     1        -     -     1     u11-14

 FCVTPS (vector, 4H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPS_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPS_v_4H.html)     1        -     -     1     u11-14

 FCVTPS (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPS_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPS_v_8H.html)     1        -     -     1     u11-14

 FCVTPS (vector, 2S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPS_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPS_v_2S.html)     1        -     -     1     u11-14

 FCVTPS (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPS_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPS_v_4S.html)     1        -     -     1     u11-14

 FCVTPS (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPS_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPS_v_2D.html)     1        -     -     1     u11-14

FCVTPU (to gpr)                           ≤13        0.5      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTPU (scalar, H to W)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPU_s_H_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPU_s_H_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTPU (scalar, H to X)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPU_s_H_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPU_s_H_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTPU (scalar, S to W)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPU_s_S_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPU_s_S_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTPU (scalar, S to X)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPU_s_S_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPU_s_S_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTPU (scalar, D to W)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPU_s_D_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPU_s_D_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTPU (scalar, D to X)                  [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPU_s_D_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPU_s_D_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

FCVTPU                                    3          0.25     1        -     -     1     u11-14

 FCVTPU (scalar, H to H)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPU_s_H_to_H_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPU_s_H_to_H_1.html)     1        -     -     1     u11-14

 FCVTPU (scalar, S to S)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPU_s_S_to_S_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPU_s_S_to_S_1.html)     1        -     -     1     u11-14

 FCVTPU (scalar, D to D)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPU_s_D_to_D_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPU_s_D_to_D_1.html)     1        -     -     1     u11-14

 FCVTPU (vector, 4H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPU_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPU_v_4H.html)     1        -     -     1     u11-14

 FCVTPU (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPU_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPU_v_8H.html)     1        -     -     1     u11-14

 FCVTPU (vector, 2S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPU_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPU_v_2S.html)     1        -     -     1     u11-14

 FCVTPU (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPU_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPU_v_4S.html)     1        -     -     1     u11-14

 FCVTPU (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPU_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTPU_v_2D.html)     1        -     -     1     u11-14

FCVTXN                                    3          0.25     1        -     -     1     u11-14

 FCVTXN (scalar, D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTXN_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTXN_s_D.html)     1        -     -     1     u11-14

 FCVTXN (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTXN_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTXN_v_2D.html)     1        -     -     1     u11-14

FCVTXN2 (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTXN2_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTXN2_v_2D.html)     1        -     -     1     u11-14

FCVTZS (to gpr)                           ≤13        0.5      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTZS (scalar, integer, H to W)         [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_int_H_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_int_H_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTZS (scalar, integer, H to X)         [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_int_H_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_int_H_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTZS (scalar, integer, S to W)         [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_int_S_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_int_S_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTZS (scalar, integer, S to X)         [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_int_S_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_int_S_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTZS (scalar, integer, D to W)         [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_int_D_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_int_D_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTZS (scalar, integer, D to X)         [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_int_D_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_int_D_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

FCVTZS                                    3          0.25     1        -     -     1     u11-14

 FCVTZS (scalar, integer, H to H)         [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_int_H_to_H_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_int_H_to_H_1.html)     1        -     -     1     u11-14

 FCVTZS (scalar, integer, S to S)         [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_int_S_to_S_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_int_S_to_S_1.html)     1        -     -     1     u11-14

 FCVTZS (scalar, integer, D to D)         [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_int_D_to_D_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_int_D_to_D_1.html)     1        -     -     1     u11-14

 FCVTZS (vector, integer, 4H)             [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_v_int_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_v_int_4H.html)     1        -     -     1     u11-14

 FCVTZS (vector, integer, 8H)             [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_v_int_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_v_int_8H.html)     1        -     -     1     u11-14

 FCVTZS (vector, integer, 2S)             [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_v_int_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_v_int_2S.html)     1        -     -     1     u11-14

 FCVTZS (vector, integer, 4S)             [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_v_int_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_v_int_4S.html)     1        -     -     1     u11-14

 FCVTZS (vector, integer, 2D)             [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_v_int_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_v_int_2D.html)     1        -     -     1     u11-14

FCVTZS (to gpr)                           ≤13        0.5      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTZS (scalar, fixed-point, H to W)     [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_fp_H_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_fp_H_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTZS (scalar, fixed-point, H to X)     [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_fp_H_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_fp_H_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTZS (scalar, fixed-point, S to W)     [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_fp_S_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_fp_S_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTZS (scalar, fixed-point, S to X)     [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_fp_S_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_fp_S_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTZS (scalar, fixed-point, D to W)     [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_fp_D_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_fp_D_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTZS (scalar, fixed-point, D to X)     [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_fp_D_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_fp_D_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

FCVTZS                                    3          0.25     1        -     -     1     u11-14

 FCVTZS (scalar, fixed-point, H to H)     [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_fp_H_to_H_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_fp_H_to_H_1.html)     1        -     -     1     u11-14

 FCVTZS (scalar, fixed-point, S to S)     [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_fp_S_to_S_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_fp_S_to_S_1.html)     1        -     -     1     u11-14

 FCVTZS (scalar, fixed-point, D to D)     [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_fp_D_to_D_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_s_fp_D_to_D_1.html)     1        -     -     1     u11-14

 FCVTZS (vector, fixed-point, 4H)         [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_v_fp_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_v_fp_4H.html)     1        -     -     1     u11-14

 FCVTZS (vector, fixed-point, 8H)         [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_v_fp_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_v_fp_8H.html)     1        -     -     1     u11-14

 FCVTZS (vector, fixed-point, 2S)         [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_v_fp_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_v_fp_2S.html)     1        -     -     1     u11-14

 FCVTZS (vector, fixed-point, 4S)         [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_v_fp_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_v_fp_4S.html)     1        -     -     1     u11-14

 FCVTZS (vector, fixed-point, 2D)         [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_v_fp_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZS_v_fp_2D.html)     1        -     -     1     u11-14

FCVTZU (to gpr)                           ≤13        0.5      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTZU (scalar, integer, H to W)         [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_int_H_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_int_H_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTZU (scalar, integer, H to X)         [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_int_H_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_int_H_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTZU (scalar, integer, S to W)         [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_int_S_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_int_S_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTZU (scalar, integer, S to X)         [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_int_S_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_int_S_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTZU (scalar, integer, D to W)         [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_int_D_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_int_D_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTZU (scalar, integer, D to X)         [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_int_D_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_int_D_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

FCVTZU                                    3          0.25     1        -     -     1     u11-14

 FCVTZU (scalar, integer, H to H)         [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_int_H_to_H_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_int_H_to_H_1.html)     1        -     -     1     u11-14

 FCVTZU (scalar, integer, S to S)         [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_int_S_to_S_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_int_S_to_S_1.html)     1        -     -     1     u11-14

 FCVTZU (scalar, integer, D to D)         [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_int_D_to_D_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_int_D_to_D_1.html)     1        -     -     1     u11-14

 FCVTZU (vector, integer, 4H)             [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_v_int_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_v_int_4H.html)     1        -     -     1     u11-14

 FCVTZU (vector, integer, 8H)             [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_v_int_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_v_int_8H.html)     1        -     -     1     u11-14

 FCVTZU (vector, integer, 2S)             [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_v_int_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_v_int_2S.html)     1        -     -     1     u11-14

 FCVTZU (vector, integer, 4S)             [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_v_int_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_v_int_4S.html)     1        -     -     1     u11-14

 FCVTZU (vector, integer, 2D)             [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_v_int_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_v_int_2D.html)     1        -     -     1     u11-14

FCVTZU (to gpr)                           ≤13        0.5      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTZU (scalar, fixed-point, H to W)     [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_fp_H_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_fp_H_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTZU (scalar, fixed-point, H to X)     [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_fp_H_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_fp_H_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTZU (scalar, fixed-point, S to W)     [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_fp_S_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_fp_S_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTZU (scalar, fixed-point, S to X)     [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_fp_S_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_fp_S_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTZU (scalar, fixed-point, D to W)     [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_fp_D_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_fp_D_to_W.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

 FCVTZU (scalar, fixed-point, D to X)     [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_fp_D_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_fp_D_to_X.html)      2        1     -     2     u3/4?, u13/14?, u11-14?

FCVTZU                                    3          0.25     1        -     -     1     u11-14

 FCVTZU (scalar, fixed-point, H to H)     [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_fp_H_to_H_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_fp_H_to_H_1.html)     1        -     -     1     u11-14

 FCVTZU (scalar, fixed-point, S to S)     [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_fp_S_to_S_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_fp_S_to_S_1.html)     1        -     -     1     u11-14

 FCVTZU (scalar, fixed-point, D to D)     [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_fp_D_to_D_1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_s_fp_D_to_D_1.html)     1        -     -     1     u11-14

 FCVTZU (vector, fixed-point, 4H)         [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_v_fp_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_v_fp_4H.html)     1        -     -     1     u11-14

 FCVTZU (vector, fixed-point, 8H)         [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_v_fp_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_v_fp_8H.html)     1        -     -     1     u11-14

 FCVTZU (vector, fixed-point, 2S)         [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_v_fp_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_v_fp_2S.html)     1        -     -     1     u11-14

 FCVTZU (vector, fixed-point, 4S)         [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_v_fp_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_v_fp_4S.html)     1        -     -     1     u11-14

 FCVTZU (vector, fixed-point, 2D)         [3](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_v_fp_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FCVTZU_v_fp_2D.html)     1        -     -     1     u11-14

FDIV (vector, 4H)                         [7](https://dougallj.github.io/applecpu/measurements/firestorm/FDIV_v_4H.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FDIV_v_4H.html)        1        -     -     1     u14

FDIV (vector, 8H)                         [7](https://dougallj.github.io/applecpu/measurements/firestorm/FDIV_v_8H.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FDIV_v_8H.html)        1        -     -     1     u14

FDIV (vector, 2S)                         [8](https://dougallj.github.io/applecpu/measurements/firestorm/FDIV_v_2S.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FDIV_v_2S.html)        1        -     -     1     u14

FDIV (vector, 4S)                         [8](https://dougallj.github.io/applecpu/measurements/firestorm/FDIV_v_4S.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FDIV_v_4S.html)        1        -     -     1     u14

FDIV (vector, 2D)                         [10](https://dougallj.github.io/applecpu/measurements/firestorm/FDIV_v_2D.html)         [1](https://dougallj.github.io/applecpu/measurements/firestorm/FDIV_v_2D.html)        1        -     -     1     u14

FDIV (scalar, H)                          [7](https://dougallj.github.io/applecpu/measurements/firestorm/FDIV_s_H.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FDIV_s_H.html)        1        -     -     1     u14

FDIV (scalar, S)                          [8](https://dougallj.github.io/applecpu/measurements/firestorm/FDIV_s_S.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FDIV_s_S.html)        1        -     -     1     u14

FDIV (scalar, D)                          [10](https://dougallj.github.io/applecpu/measurements/firestorm/FDIV_s_D.html)         [1](https://dougallj.github.io/applecpu/measurements/firestorm/FDIV_s_D.html)        1        -     -     1     u14

FJCVTZS                                   [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/FJCVTZS.html)        [1](https://dougallj.github.io/applecpu/measurements/firestorm/FJCVTZS.html)        2        1     -     2

FMADD                                     4          0.25     1        -     -     1     u11-14

 FMADD (scalar, H)                        [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMADD_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMADD_s_H.html)     1        -     -     1     u11-14

 FMADD (scalar, S)                        [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMADD_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMADD_s_S.html)     1        -     -     1     u11-14

 FMADD (scalar, D)                        [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMADD_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMADD_s_D.html)     1        -     -     1     u11-14

FMAX                                      2          0.25     1        -     -     1     u11-14

 FMAX (vector, 4H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMAX_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAX_v_4H.html)     1        -     -     1     u11-14

 FMAX (vector, 8H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMAX_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAX_v_8H.html)     1        -     -     1     u11-14

 FMAX (vector, 2S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMAX_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAX_v_2S.html)     1        -     -     1     u11-14

 FMAX (vector, 4S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMAX_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAX_v_4S.html)     1        -     -     1     u11-14

 FMAX (vector, 2D)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMAX_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAX_v_2D.html)     1        -     -     1     u11-14

 FMAX (scalar, H)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMAX_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAX_s_H.html)     1        -     -     1     u11-14

 FMAX (scalar, S)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMAX_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAX_s_S.html)     1        -     -     1     u11-14

 FMAX (scalar, D)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMAX_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAX_s_D.html)     1        -     -     1     u11-14

FMAXNM                                    2          0.25     1        -     -     1     u11-14

 FMAXNM (vector, 4H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNM_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNM_v_4H.html)     1        -     -     1     u11-14

 FMAXNM (vector, 8H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNM_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNM_v_8H.html)     1        -     -     1     u11-14

 FMAXNM (vector, 2S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNM_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNM_v_2S.html)     1        -     -     1     u11-14

 FMAXNM (vector, 4S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNM_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNM_v_4S.html)     1        -     -     1     u11-14

 FMAXNM (vector, 2D)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNM_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNM_v_2D.html)     1        -     -     1     u11-14

 FMAXNM (scalar, H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNM_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNM_s_H.html)     1        -     -     1     u11-14

 FMAXNM (scalar, S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNM_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNM_s_S.html)     1        -     -     1     u11-14

 FMAXNM (scalar, D)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNM_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNM_s_D.html)     1        -     -     1     u11-14

FMAXNMP                                   2          0.25     1        -     -     1     u11-14

 FMAXNMP (scalar)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNMP_s.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNMP_s.html)     1        -     -     1     u11-14

 FMAXNMP (vector, 4H)                     [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNMP_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNMP_v_4H.html)     1        -     -     1     u11-14

 FMAXNMP (vector, 8H)                     [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNMP_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNMP_v_8H.html)     1        -     -     1     u11-14

 FMAXNMP (vector, 2S)                     [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNMP_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNMP_v_2S.html)     1        -     -     1     u11-14

 FMAXNMP (vector, 4S)                     [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNMP_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNMP_v_4S.html)     1        -     -     1     u11-14

 FMAXNMP (vector, 2D)                     [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNMP_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNMP_v_2D.html)     1        -     -     1     u11-14

FMAXNMV                                   3          0.25     1        -     -     1     u11-14

 FMAXNMV (4H)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNMV_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNMV_4H.html)     1        -     -     1     u11-14

 FMAXNMV (8H)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNMV_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNMV_8H.html)     1        -     -     1     u11-14

 FMAXNMV (4S)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNMV_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXNMV_4S.html)     1        -     -     1     u11-14

FMAXP                                     2          0.25     1        -     -     1     u11-14

 FMAXP (scalar)                           [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXP_s.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXP_s.html)     1        -     -     1     u11-14

 FMAXP (vector, 4H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXP_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXP_v_4H.html)     1        -     -     1     u11-14

 FMAXP (vector, 8H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXP_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXP_v_8H.html)     1        -     -     1     u11-14

 FMAXP (vector, 2S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXP_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXP_v_2S.html)     1        -     -     1     u11-14

 FMAXP (vector, 4S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXP_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXP_v_4S.html)     1        -     -     1     u11-14

 FMAXP (vector, 2D)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXP_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXP_v_2D.html)     1        -     -     1     u11-14

FMAXV                                     3          0.25     1        -     -     1     u11-14

 FMAXV (4H)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXV_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXV_4H.html)     1        -     -     1     u11-14

 FMAXV (8H)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXV_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXV_8H.html)     1        -     -     1     u11-14

 FMAXV (4S)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXV_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMAXV_4S.html)     1        -     -     1     u11-14

FMIN                                      2          0.25     1        -     -     1     u11-14

 FMIN (vector, 4H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMIN_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMIN_v_4H.html)     1        -     -     1     u11-14

 FMIN (vector, 8H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMIN_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMIN_v_8H.html)     1        -     -     1     u11-14

 FMIN (vector, 2S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMIN_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMIN_v_2S.html)     1        -     -     1     u11-14

 FMIN (vector, 4S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMIN_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMIN_v_4S.html)     1        -     -     1     u11-14

 FMIN (vector, 2D)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMIN_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMIN_v_2D.html)     1        -     -     1     u11-14

 FMIN (scalar, H)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMIN_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMIN_s_H.html)     1        -     -     1     u11-14

 FMIN (scalar, S)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMIN_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMIN_s_S.html)     1        -     -     1     u11-14

 FMIN (scalar, D)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMIN_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMIN_s_D.html)     1        -     -     1     u11-14

FMINNM                                    2          0.25     1        -     -     1     u11-14

 FMINNM (vector, 4H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNM_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNM_v_4H.html)     1        -     -     1     u11-14

 FMINNM (vector, 8H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNM_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNM_v_8H.html)     1        -     -     1     u11-14

 FMINNM (vector, 2S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNM_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNM_v_2S.html)     1        -     -     1     u11-14

 FMINNM (vector, 4S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNM_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNM_v_4S.html)     1        -     -     1     u11-14

 FMINNM (vector, 2D)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNM_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNM_v_2D.html)     1        -     -     1     u11-14

 FMINNM (scalar, H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNM_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNM_s_H.html)     1        -     -     1     u11-14

 FMINNM (scalar, S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNM_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNM_s_S.html)     1        -     -     1     u11-14

 FMINNM (scalar, D)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNM_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNM_s_D.html)     1        -     -     1     u11-14

FMINNMP                                   2          0.25     1        -     -     1     u11-14

 FMINNMP (scalar)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNMP_s.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNMP_s.html)     1        -     -     1     u11-14

 FMINNMP (vector, 4H)                     [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNMP_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNMP_v_4H.html)     1        -     -     1     u11-14

 FMINNMP (vector, 8H)                     [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNMP_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNMP_v_8H.html)     1        -     -     1     u11-14

 FMINNMP (vector, 2S)                     [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNMP_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNMP_v_2S.html)     1        -     -     1     u11-14

 FMINNMP (vector, 4S)                     [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNMP_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNMP_v_4S.html)     1        -     -     1     u11-14

 FMINNMP (vector, 2D)                     [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNMP_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNMP_v_2D.html)     1        -     -     1     u11-14

FMINNMV                                   3          0.25     1        -     -     1     u11-14

 FMINNMV (4H)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNMV_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNMV_4H.html)     1        -     -     1     u11-14

 FMINNMV (8H)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNMV_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNMV_8H.html)     1        -     -     1     u11-14

 FMINNMV (4S)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNMV_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMINNMV_4S.html)     1        -     -     1     u11-14

FMINP                                     2          0.25     1        -     -     1     u11-14

 FMINP (scalar)                           [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMINP_s.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMINP_s.html)     1        -     -     1     u11-14

 FMINP (vector, 4H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMINP_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMINP_v_4H.html)     1        -     -     1     u11-14

 FMINP (vector, 8H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMINP_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMINP_v_8H.html)     1        -     -     1     u11-14

 FMINP (vector, 2S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMINP_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMINP_v_2S.html)     1        -     -     1     u11-14

 FMINP (vector, 4S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMINP_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMINP_v_4S.html)     1        -     -     1     u11-14

 FMINP (vector, 2D)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMINP_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMINP_v_2D.html)     1        -     -     1     u11-14

FMINV                                     3          0.25     1        -     -     1     u11-14

 FMINV (4H)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/FMINV_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMINV_4H.html)     1        -     -     1     u11-14

 FMINV (8H)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/FMINV_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMINV_8H.html)     1        -     -     1     u11-14

 FMINV (4S)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/FMINV_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMINV_4S.html)     1        -     -     1     u11-14

FMLA                                      4          0.25     1        -     -     1     u11-14

 FMLA (by element, H)                     [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLA_by_el_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLA_by_el_H.html)     1        -     -     1     u11-14

 FMLA (by element, S)                     [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLA_by_el_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLA_by_el_S.html)     1        -     -     1     u11-14

 FMLA (by element, D)                     [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLA_by_el_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLA_by_el_D.html)     1        -     -     1     u11-14

 FMLA (by element, 4H)                    [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLA_by_el_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLA_by_el_4H.html)     1        -     -     1     u11-14

 FMLA (by element, 8H)                    [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLA_by_el_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLA_by_el_8H.html)     1        -     -     1     u11-14

 FMLA (by element, 2S)                    [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLA_by_el_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLA_by_el_2S.html)     1        -     -     1     u11-14

 FMLA (by element, 4S)                    [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLA_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLA_by_el_4S.html)     1        -     -     1     u11-14

 FMLA (by element, 2D)                    [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLA_by_el_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLA_by_el_2D.html)     1        -     -     1     u11-14

 FMLA (vector, 4H)                        [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLA_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLA_v_4H.html)     1        -     -     1     u11-14

 FMLA (vector, 8H)                        [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLA_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLA_v_8H.html)     1        -     -     1     u11-14

 FMLA (vector, 2S)                        [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLA_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLA_v_2S.html)     1        -     -     1     u11-14

 FMLA (vector, 4S)                        [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLA_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLA_v_4S.html)     1        -     -     1     u11-14

 FMLA (vector, 2D)                        [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLA_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLA_v_2D.html)     1        -     -     1     u11-14

FMLAL                                     4          0.25     1        -     -     1     u11-14

 FMLAL (by element, 2S)                   [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLAL_by_el_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLAL_by_el_2S.html)     1        -     -     1     u11-14

 FMLAL (by element, 4S)                   [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLAL_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLAL_by_el_4S.html)     1        -     -     1     u11-14

FMLAL2                                    4          0.25     1        -     -     1     u11-14

 FMLAL2 (by element, 2S)                  [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLAL2_by_el_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLAL2_by_el_2S.html)     1        -     -     1     u11-14

 FMLAL2 (by element, 4S)                  [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLAL2_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLAL2_by_el_4S.html)     1        -     -     1     u11-14

FMLAL                                     4          0.25     1        -     -     1     u11-14

 FMLAL (vector, 2S)                       [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLAL_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLAL_v_2S.html)     1        -     -     1     u11-14

 FMLAL (vector, 4S)                       [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLAL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLAL_v_4S.html)     1        -     -     1     u11-14

FMLAL2                                    4          0.25     1        -     -     1     u11-14

 FMLAL2 (vector, 2S)                      [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLAL2_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLAL2_v_2S.html)     1        -     -     1     u11-14

 FMLAL2 (vector, 4S)                      [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLAL2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLAL2_v_4S.html)     1        -     -     1     u11-14

FMLS                                      4          0.25     1        -     -     1     u11-14

 FMLS (by element, H)                     [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLS_by_el_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLS_by_el_H.html)     1        -     -     1     u11-14

 FMLS (by element, S)                     [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLS_by_el_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLS_by_el_S.html)     1        -     -     1     u11-14

 FMLS (by element, D)                     [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLS_by_el_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLS_by_el_D.html)     1        -     -     1     u11-14

 FMLS (by element, 4H)                    [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLS_by_el_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLS_by_el_4H.html)     1        -     -     1     u11-14

 FMLS (by element, 8H)                    [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLS_by_el_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLS_by_el_8H.html)     1        -     -     1     u11-14

 FMLS (by element, 2S)                    [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLS_by_el_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLS_by_el_2S.html)     1        -     -     1     u11-14

 FMLS (by element, 4S)                    [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLS_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLS_by_el_4S.html)     1        -     -     1     u11-14

 FMLS (by element, 2D)                    [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLS_by_el_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLS_by_el_2D.html)     1        -     -     1     u11-14

 FMLS (vector, 4H)                        [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLS_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLS_v_4H.html)     1        -     -     1     u11-14

 FMLS (vector, 8H)                        [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLS_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLS_v_8H.html)     1        -     -     1     u11-14

 FMLS (vector, 2S)                        [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLS_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLS_v_2S.html)     1        -     -     1     u11-14

 FMLS (vector, 4S)                        [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLS_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLS_v_4S.html)     1        -     -     1     u11-14

 FMLS (vector, 2D)                        [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLS_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLS_v_2D.html)     1        -     -     1     u11-14

FMLSL                                     4          0.25     1        -     -     1     u11-14

 FMLSL (by element, 2S)                   [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLSL_by_el_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLSL_by_el_2S.html)     1        -     -     1     u11-14

 FMLSL (by element, 4S)                   [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLSL_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLSL_by_el_4S.html)     1        -     -     1     u11-14

FMLSL2                                    4          0.25     1        -     -     1     u11-14

 FMLSL2 (by element, 2S)                  [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLSL2_by_el_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLSL2_by_el_2S.html)     1        -     -     1     u11-14

 FMLSL2 (by element, 4S)                  [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLSL2_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLSL2_by_el_4S.html)     1        -     -     1     u11-14

FMLSL                                     4          0.25     1        -     -     1     u11-14

 FMLSL (vector, 2S)                       [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLSL_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLSL_v_2S.html)     1        -     -     1     u11-14

 FMLSL (vector, 4S)                       [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLSL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLSL_v_4S.html)     1        -     -     1     u11-14

FMLSL2                                    4          0.25     1        -     -     1     u11-14

 FMLSL2 (vector, 2S)                      [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLSL2_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLSL2_v_2S.html)     1        -     -     1     u11-14

 FMLSL2 (vector, 4S)                      [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMLSL2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMLSL2_v_4S.html)     1        -     -     1     u11-14

FMOV (H to W)                             [≤10](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_H_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_H_to_W.html)      1        1     -     1     u13/14, u3/4?

FMOV (H to X)                             [≤10](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_H_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_H_to_X.html)      1        1     -     1     u13/14, u3/4?

FMOV (S to W)                             [≤10](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_S_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_S_to_W.html)      1        1     -     1     u13/14, u3/4?

FMOV (D to X)                             [≤10](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_D_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_D_to_X.html)      1        1     -     1     u13/14, u3/4?

FMOV (D\[1\] to X)                          [≤10](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_D_1_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_D_1_to_X.html)      1        1     -     1     u13/14, u3/4?

FMOV (H from W)                           [≤10](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_H_from_W.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_H_from_W.html)    1        -     1     -     u8-10

FMOV (H from X)                           [≤10](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_H_from_X.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_H_from_X.html)    1        -     1     -     u8-10

FMOV (S from W)                           [≤10](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_S_from_W.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_S_from_W.html)    1        -     1     -     u8-10

FMOV (D from X)                           [≤10](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_D_from_X.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_D_from_X.html)    1        -     1     -     u8-10

FMOV (D\[1\] from X)                        [≤12](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_D_1_from_X.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_D_1_from_X.html)    2        -     1     1     u8-10, u11-14?

FMOV (register)                           2          0.25     1        -     -     1     u11-14

 FMOV (register, H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_reg_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_reg_H.html)     1        -     -     1     u11-14

 FMOV (register, S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_reg_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_reg_S.html)     1        -     -     1     u11-14

 FMOV (register, D)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_reg_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_reg_D.html)     1        -     -     1     u11-14

FMOV (immediate)                                     0.25     1        -     -     1     u11-14

 FMOV (scalar, immediate, H)              [](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_s_imm_H.html)           [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_s_imm_H.html)     1        -     -     1     u11-14

 FMOV (scalar, immediate, S)              [](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_s_imm_S.html)           [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_s_imm_S.html)     1        -     -     1     u11-14

 FMOV (scalar, immediate, D)              [](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_s_imm_D.html)           [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_s_imm_D.html)     1        -     -     1     u11-14

 FMOV (vector, immediate, 4H)             [](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_v_imm_4H.html)           [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_v_imm_4H.html)     1        -     -     1     u11-14

 FMOV (vector, immediate, 8H)             [](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_v_imm_8H.html)           [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_v_imm_8H.html)     1        -     -     1     u11-14

 FMOV (vector, immediate, 2S)             [](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_v_imm_2S.html)           [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_v_imm_2S.html)     1        -     -     1     u11-14

 FMOV (vector, immediate, 4S)             [](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_v_imm_4S.html)           [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_v_imm_4S.html)     1        -     -     1     u11-14

 FMOV (vector, immediate, 2D)             [](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_v_imm_2D.html)           [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMOV_v_imm_2D.html)     1        -     -     1     u11-14

FMSUB                                     4          0.25     1        -     -     1     u11-14

 FMSUB (scalar, H)                        [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMSUB_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMSUB_s_H.html)     1        -     -     1     u11-14

 FMSUB (scalar, S)                        [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMSUB_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMSUB_s_S.html)     1        -     -     1     u11-14

 FMSUB (scalar, D)                        [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMSUB_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMSUB_s_D.html)     1        -     -     1     u11-14

FMUL                                      4          0.25     1        -     -     1     u11-14

 FMUL (by element, 4H)                    [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMUL_by_el_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMUL_by_el_4H.html)     1        -     -     1     u11-14

 FMUL (by element, 8H)                    [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMUL_by_el_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMUL_by_el_8H.html)     1        -     -     1     u11-14

 FMUL (by element, 2S)                    [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMUL_by_el_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMUL_by_el_2S.html)     1        -     -     1     u11-14

 FMUL (by element, 4S)                    [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMUL_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMUL_by_el_4S.html)     1        -     -     1     u11-14

 FMUL (by element, 2D)                    [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMUL_by_el_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMUL_by_el_2D.html)     1        -     -     1     u11-14

 FMUL (vector, 4H)                        [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMUL_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMUL_v_4H.html)     1        -     -     1     u11-14

 FMUL (vector, 8H)                        [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMUL_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMUL_v_8H.html)     1        -     -     1     u11-14

 FMUL (vector, 2S)                        [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMUL_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMUL_v_2S.html)     1        -     -     1     u11-14

 FMUL (vector, 4S)                        [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMUL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMUL_v_4S.html)     1        -     -     1     u11-14

 FMUL (vector, 2D)                        [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMUL_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMUL_v_2D.html)     1        -     -     1     u11-14

 FMUL (scalar, H)                         [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMUL_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMUL_s_H.html)     1        -     -     1     u11-14

 FMUL (scalar, S)                         [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMUL_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMUL_s_S.html)     1        -     -     1     u11-14

 FMUL (scalar, D)                         [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMUL_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMUL_s_D.html)     1        -     -     1     u11-14

FMULX                                     4          0.25     1        -     -     1     u11-14

 FMULX (vector, 4H)                       [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMULX_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMULX_v_4H.html)     1        -     -     1     u11-14

 FMULX (vector, 8H)                       [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMULX_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMULX_v_8H.html)     1        -     -     1     u11-14

 FMULX (vector, 2S)                       [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMULX_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMULX_v_2S.html)     1        -     -     1     u11-14

 FMULX (vector, 4S)                       [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMULX_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMULX_v_4S.html)     1        -     -     1     u11-14

 FMULX (vector, 2D)                       [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMULX_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMULX_v_2D.html)     1        -     -     1     u11-14

 FMULX (scalar, H)                        [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMULX_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMULX_s_H.html)     1        -     -     1     u11-14

 FMULX (scalar, S)                        [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMULX_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMULX_s_S.html)     1        -     -     1     u11-14

 FMULX (scalar, D)                        [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMULX_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMULX_s_D.html)     1        -     -     1     u11-14

 FMULX (by element, 4H)                   [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMULX_by_el_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMULX_by_el_4H.html)     1        -     -     1     u11-14

 FMULX (by element, 8H)                   [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMULX_by_el_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMULX_by_el_8H.html)     1        -     -     1     u11-14

 FMULX (by element, 2S)                   [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMULX_by_el_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMULX_by_el_2S.html)     1        -     -     1     u11-14

 FMULX (by element, 4S)                   [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMULX_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMULX_by_el_4S.html)     1        -     -     1     u11-14

 FMULX (by element, 2D)                   [4](https://dougallj.github.io/applecpu/measurements/firestorm/FMULX_by_el_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FMULX_by_el_2D.html)     1        -     -     1     u11-14

FNEG                                      2          0.25     1        -     -     1     u11-14

 FNEG (scalar, H)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/FNEG_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FNEG_s_H.html)     1        -     -     1     u11-14

 FNEG (scalar, S)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/FNEG_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FNEG_s_S.html)     1        -     -     1     u11-14

 FNEG (scalar, D)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/FNEG_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FNEG_s_D.html)     1        -     -     1     u11-14

 FNEG (vector, 4H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FNEG_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FNEG_v_4H.html)     1        -     -     1     u11-14

 FNEG (vector, 8H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FNEG_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FNEG_v_8H.html)     1        -     -     1     u11-14

 FNEG (vector, 2S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FNEG_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FNEG_v_2S.html)     1        -     -     1     u11-14

 FNEG (vector, 4S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FNEG_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FNEG_v_4S.html)     1        -     -     1     u11-14

 FNEG (vector, 2D)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/FNEG_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FNEG_v_2D.html)     1        -     -     1     u11-14

FNMADD                                    4          0.25     1        -     -     1     u11-14

 FNMADD (scalar, H)                       [4](https://dougallj.github.io/applecpu/measurements/firestorm/FNMADD_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FNMADD_s_H.html)     1        -     -     1     u11-14

 FNMADD (scalar, S)                       [4](https://dougallj.github.io/applecpu/measurements/firestorm/FNMADD_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FNMADD_s_S.html)     1        -     -     1     u11-14

 FNMADD (scalar, D)                       [4](https://dougallj.github.io/applecpu/measurements/firestorm/FNMADD_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FNMADD_s_D.html)     1        -     -     1     u11-14

FNMSUB                                    4          0.25     1        -     -     1     u11-14

 FNMSUB (scalar, H)                       [4](https://dougallj.github.io/applecpu/measurements/firestorm/FNMSUB_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FNMSUB_s_H.html)     1        -     -     1     u11-14

 FNMSUB (scalar, S)                       [4](https://dougallj.github.io/applecpu/measurements/firestorm/FNMSUB_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FNMSUB_s_S.html)     1        -     -     1     u11-14

 FNMSUB (scalar, D)                       [4](https://dougallj.github.io/applecpu/measurements/firestorm/FNMSUB_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FNMSUB_s_D.html)     1        -     -     1     u11-14

FNMUL                                     4          0.25     1        -     -     1     u11-14

 FNMUL (scalar, H)                        [4](https://dougallj.github.io/applecpu/measurements/firestorm/FNMUL_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FNMUL_s_H.html)     1        -     -     1     u11-14

 FNMUL (scalar, S)                        [4](https://dougallj.github.io/applecpu/measurements/firestorm/FNMUL_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FNMUL_s_S.html)     1        -     -     1     u11-14

 FNMUL (scalar, D)                        [4](https://dougallj.github.io/applecpu/measurements/firestorm/FNMUL_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FNMUL_s_D.html)     1        -     -     1     u11-14

FRECPE                                    3          1        1        -     -     1     u14

 FRECPE (scalar, H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPE_s_H.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPE_s_H.html)        1        -     -     1     u14

 FRECPE (scalar, S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPE_s_S.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPE_s_S.html)        1        -     -     1     u14

 FRECPE (scalar, D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPE_s_D.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPE_s_D.html)        1        -     -     1     u14

 FRECPE (vector, 4H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPE_v_4H.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPE_v_4H.html)        1        -     -     1     u14

 FRECPE (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPE_v_8H.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPE_v_8H.html)        1        -     -     1     u14

 FRECPE (vector, 2S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPE_v_2S.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPE_v_2S.html)        1        -     -     1     u14

 FRECPE (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPE_v_4S.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPE_v_4S.html)        1        -     -     1     u14

 FRECPE (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPE_v_2D.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPE_v_2D.html)        1        -     -     1     u14

FRECPS                                    4          0.25     1        -     -     1     u11-14

 FRECPS (vector, 4H)                      [4](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPS_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPS_v_4H.html)     1        -     -     1     u11-14

 FRECPS (vector, 8H)                      [4](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPS_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPS_v_8H.html)     1        -     -     1     u11-14

 FRECPS (vector, 2S)                      [4](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPS_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPS_v_2S.html)     1        -     -     1     u11-14

 FRECPS (vector, 4S)                      [4](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPS_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPS_v_4S.html)     1        -     -     1     u11-14

 FRECPS (vector, 2D)                      [4](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPS_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPS_v_2D.html)     1        -     -     1     u11-14

 FRECPS (scalar, H)                       [4](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPS_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPS_s_H.html)     1        -     -     1     u11-14

 FRECPS (scalar, S)                       [4](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPS_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPS_s_S.html)     1        -     -     1     u11-14

 FRECPS (scalar, D)                       [4](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPS_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPS_s_D.html)     1        -     -     1     u11-14

FRECPX                                    3          1        1        -     -     1     u14

 FRECPX (scalar, H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPX_s_H.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPX_s_H.html)        1        -     -     1     u14

 FRECPX (scalar, S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPX_s_S.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPX_s_S.html)        1        -     -     1     u14

 FRECPX (scalar, D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPX_s_D.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FRECPX_s_D.html)        1        -     -     1     u14

FRINT32X                                  3          0.25     1        -     -     1     u11-14

 FRINT32X (scalar, S)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT32X_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT32X_s_S.html)     1        -     -     1     u11-14

 FRINT32X (scalar, D)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT32X_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT32X_s_D.html)     1        -     -     1     u11-14

 FRINT32X (vector, 2S)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT32X_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT32X_v_2S.html)     1        -     -     1     u11-14

 FRINT32X (vector, 4S)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT32X_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT32X_v_4S.html)     1        -     -     1     u11-14

 FRINT32X (vector, 2D)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT32X_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT32X_v_2D.html)     1        -     -     1     u11-14

FRINT32Z                                  3          0.25     1        -     -     1     u11-14

 FRINT32Z (scalar, S)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT32Z_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT32Z_s_S.html)     1        -     -     1     u11-14

 FRINT32Z (scalar, D)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT32Z_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT32Z_s_D.html)     1        -     -     1     u11-14

 FRINT32Z (vector, 2S)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT32Z_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT32Z_v_2S.html)     1        -     -     1     u11-14

 FRINT32Z (vector, 4S)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT32Z_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT32Z_v_4S.html)     1        -     -     1     u11-14

 FRINT32Z (vector, 2D)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT32Z_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT32Z_v_2D.html)     1        -     -     1     u11-14

FRINT64X                                  3          0.25     1        -     -     1     u11-14

 FRINT64X (scalar, S)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT64X_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT64X_s_S.html)     1        -     -     1     u11-14

 FRINT64X (scalar, D)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT64X_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT64X_s_D.html)     1        -     -     1     u11-14

 FRINT64X (vector, 2S)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT64X_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT64X_v_2S.html)     1        -     -     1     u11-14

 FRINT64X (vector, 4S)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT64X_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT64X_v_4S.html)     1        -     -     1     u11-14

 FRINT64X (vector, 2D)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT64X_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT64X_v_2D.html)     1        -     -     1     u11-14

FRINT64Z                                  3          0.25     1        -     -     1     u11-14

 FRINT64Z (scalar, S)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT64Z_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT64Z_s_S.html)     1        -     -     1     u11-14

 FRINT64Z (scalar, D)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT64Z_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT64Z_s_D.html)     1        -     -     1     u11-14

 FRINT64Z (vector, 2S)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT64Z_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT64Z_v_2S.html)     1        -     -     1     u11-14

 FRINT64Z (vector, 4S)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT64Z_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT64Z_v_4S.html)     1        -     -     1     u11-14

 FRINT64Z (vector, 2D)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT64Z_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINT64Z_v_2D.html)     1        -     -     1     u11-14

FRINTA                                    3          0.25     1        -     -     1     u11-14

 FRINTA (scalar, H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTA_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTA_s_H.html)     1        -     -     1     u11-14

 FRINTA (scalar, S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTA_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTA_s_S.html)     1        -     -     1     u11-14

 FRINTA (scalar, D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTA_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTA_s_D.html)     1        -     -     1     u11-14

 FRINTA (vector, 4H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTA_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTA_v_4H.html)     1        -     -     1     u11-14

 FRINTA (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTA_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTA_v_8H.html)     1        -     -     1     u11-14

 FRINTA (vector, 2S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTA_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTA_v_2S.html)     1        -     -     1     u11-14

 FRINTA (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTA_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTA_v_4S.html)     1        -     -     1     u11-14

 FRINTA (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTA_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTA_v_2D.html)     1        -     -     1     u11-14

FRINTI                                    3          0.25     1        -     -     1     u11-14

 FRINTI (scalar, H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTI_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTI_s_H.html)     1        -     -     1     u11-14

 FRINTI (scalar, S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTI_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTI_s_S.html)     1        -     -     1     u11-14

 FRINTI (scalar, D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTI_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTI_s_D.html)     1        -     -     1     u11-14

 FRINTI (vector, 4H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTI_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTI_v_4H.html)     1        -     -     1     u11-14

 FRINTI (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTI_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTI_v_8H.html)     1        -     -     1     u11-14

 FRINTI (vector, 2S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTI_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTI_v_2S.html)     1        -     -     1     u11-14

 FRINTI (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTI_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTI_v_4S.html)     1        -     -     1     u11-14

 FRINTI (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTI_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTI_v_2D.html)     1        -     -     1     u11-14

FRINTM                                    3          0.25     1        -     -     1     u11-14

 FRINTM (scalar, H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTM_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTM_s_H.html)     1        -     -     1     u11-14

 FRINTM (scalar, S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTM_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTM_s_S.html)     1        -     -     1     u11-14

 FRINTM (scalar, D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTM_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTM_s_D.html)     1        -     -     1     u11-14

 FRINTM (vector, 4H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTM_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTM_v_4H.html)     1        -     -     1     u11-14

 FRINTM (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTM_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTM_v_8H.html)     1        -     -     1     u11-14

 FRINTM (vector, 2S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTM_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTM_v_2S.html)     1        -     -     1     u11-14

 FRINTM (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTM_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTM_v_4S.html)     1        -     -     1     u11-14

 FRINTM (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTM_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTM_v_2D.html)     1        -     -     1     u11-14

FRINTN                                    3          0.25     1        -     -     1     u11-14

 FRINTN (scalar, H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTN_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTN_s_H.html)     1        -     -     1     u11-14

 FRINTN (scalar, S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTN_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTN_s_S.html)     1        -     -     1     u11-14

 FRINTN (scalar, D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTN_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTN_s_D.html)     1        -     -     1     u11-14

 FRINTN (vector, 4H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTN_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTN_v_4H.html)     1        -     -     1     u11-14

 FRINTN (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTN_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTN_v_8H.html)     1        -     -     1     u11-14

 FRINTN (vector, 2S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTN_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTN_v_2S.html)     1        -     -     1     u11-14

 FRINTN (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTN_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTN_v_4S.html)     1        -     -     1     u11-14

 FRINTN (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTN_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTN_v_2D.html)     1        -     -     1     u11-14

FRINTP                                    3          0.25     1        -     -     1     u11-14

 FRINTP (scalar, H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTP_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTP_s_H.html)     1        -     -     1     u11-14

 FRINTP (scalar, S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTP_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTP_s_S.html)     1        -     -     1     u11-14

 FRINTP (scalar, D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTP_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTP_s_D.html)     1        -     -     1     u11-14

 FRINTP (vector, 4H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTP_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTP_v_4H.html)     1        -     -     1     u11-14

 FRINTP (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTP_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTP_v_8H.html)     1        -     -     1     u11-14

 FRINTP (vector, 2S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTP_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTP_v_2S.html)     1        -     -     1     u11-14

 FRINTP (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTP_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTP_v_4S.html)     1        -     -     1     u11-14

 FRINTP (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTP_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTP_v_2D.html)     1        -     -     1     u11-14

FRINTX                                    3          0.25     1        -     -     1     u11-14

 FRINTX (scalar, H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTX_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTX_s_H.html)     1        -     -     1     u11-14

 FRINTX (scalar, S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTX_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTX_s_S.html)     1        -     -     1     u11-14

 FRINTX (scalar, D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTX_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTX_s_D.html)     1        -     -     1     u11-14

 FRINTX (vector, 4H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTX_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTX_v_4H.html)     1        -     -     1     u11-14

 FRINTX (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTX_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTX_v_8H.html)     1        -     -     1     u11-14

 FRINTX (vector, 2S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTX_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTX_v_2S.html)     1        -     -     1     u11-14

 FRINTX (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTX_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTX_v_4S.html)     1        -     -     1     u11-14

 FRINTX (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTX_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTX_v_2D.html)     1        -     -     1     u11-14

FRINTZ                                    3          0.25     1        -     -     1     u11-14

 FRINTZ (scalar, H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTZ_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTZ_s_H.html)     1        -     -     1     u11-14

 FRINTZ (scalar, S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTZ_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTZ_s_S.html)     1        -     -     1     u11-14

 FRINTZ (scalar, D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTZ_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTZ_s_D.html)     1        -     -     1     u11-14

 FRINTZ (vector, 4H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTZ_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTZ_v_4H.html)     1        -     -     1     u11-14

 FRINTZ (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTZ_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTZ_v_8H.html)     1        -     -     1     u11-14

 FRINTZ (vector, 2S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTZ_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTZ_v_2S.html)     1        -     -     1     u11-14

 FRINTZ (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTZ_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTZ_v_4S.html)     1        -     -     1     u11-14

 FRINTZ (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTZ_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRINTZ_v_2D.html)     1        -     -     1     u11-14

FRSQRTE                                   3          1        1        -     -     1     u14

 FRSQRTE (scalar, H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTE_s_H.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTE_s_H.html)        1        -     -     1     u14

 FRSQRTE (scalar, S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTE_s_S.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTE_s_S.html)        1        -     -     1     u14

 FRSQRTE (scalar, D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTE_s_D.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTE_s_D.html)        1        -     -     1     u14

 FRSQRTE (vector, 4H)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTE_v_4H.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTE_v_4H.html)        1        -     -     1     u14

 FRSQRTE (vector, 8H)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTE_v_8H.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTE_v_8H.html)        1        -     -     1     u14

 FRSQRTE (vector, 2S)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTE_v_2S.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTE_v_2S.html)        1        -     -     1     u14

 FRSQRTE (vector, 4S)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTE_v_4S.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTE_v_4S.html)        1        -     -     1     u14

 FRSQRTE (vector, 2D)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTE_v_2D.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTE_v_2D.html)        1        -     -     1     u14

FRSQRTS                                   4          0.25     1        -     -     1     u11-14

 FRSQRTS (vector, 4H)                     [4](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTS_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTS_v_4H.html)     1        -     -     1     u11-14

 FRSQRTS (vector, 8H)                     [4](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTS_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTS_v_8H.html)     1        -     -     1     u11-14

 FRSQRTS (vector, 2S)                     [4](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTS_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTS_v_2S.html)     1        -     -     1     u11-14

 FRSQRTS (vector, 4S)                     [4](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTS_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTS_v_4S.html)     1        -     -     1     u11-14

 FRSQRTS (vector, 2D)                     [4](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTS_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTS_v_2D.html)     1        -     -     1     u11-14

 FRSQRTS (scalar, H)                      [4](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTS_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTS_s_H.html)     1        -     -     1     u11-14

 FRSQRTS (scalar, S)                      [4](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTS_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTS_s_S.html)     1        -     -     1     u11-14

 FRSQRTS (scalar, D)                      [4](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTS_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FRSQRTS_s_D.html)     1        -     -     1     u11-14

FSQRT (scalar, H)                         [8](https://dougallj.github.io/applecpu/measurements/firestorm/FSQRT_s_H.html)          [2](https://dougallj.github.io/applecpu/measurements/firestorm/FSQRT_s_H.html)        1        -     -     1     u14

FSQRT (scalar, S)                         [10](https://dougallj.github.io/applecpu/measurements/firestorm/FSQRT_s_S.html)         [2](https://dougallj.github.io/applecpu/measurements/firestorm/FSQRT_s_S.html)        1        -     -     1     u14

FSQRT (scalar, D)                         [13](https://dougallj.github.io/applecpu/measurements/firestorm/FSQRT_s_D.html)         [2](https://dougallj.github.io/applecpu/measurements/firestorm/FSQRT_s_D.html)        1        -     -     1     u14

FSQRT (vector, 4H)                        [8](https://dougallj.github.io/applecpu/measurements/firestorm/FSQRT_v_4H.html)          [2](https://dougallj.github.io/applecpu/measurements/firestorm/FSQRT_v_4H.html)        1        -     -     1     u14

FSQRT (vector, 8H)                        [8](https://dougallj.github.io/applecpu/measurements/firestorm/FSQRT_v_8H.html)          [2](https://dougallj.github.io/applecpu/measurements/firestorm/FSQRT_v_8H.html)        1        -     -     1     u14

FSQRT (vector, 2S)                        [10](https://dougallj.github.io/applecpu/measurements/firestorm/FSQRT_v_2S.html)         [2](https://dougallj.github.io/applecpu/measurements/firestorm/FSQRT_v_2S.html)        1        -     -     1     u14

FSQRT (vector, 4S)                        [10](https://dougallj.github.io/applecpu/measurements/firestorm/FSQRT_v_4S.html)         [2](https://dougallj.github.io/applecpu/measurements/firestorm/FSQRT_v_4S.html)        1        -     -     1     u14

FSQRT (vector, 2D)                        [13](https://dougallj.github.io/applecpu/measurements/firestorm/FSQRT_v_2D.html)         [2](https://dougallj.github.io/applecpu/measurements/firestorm/FSQRT_v_2D.html)        1        -     -     1     u14

FSUB                                      3          0.25     1        -     -     1     u11-14

 FSUB (vector, 4H)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/FSUB_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FSUB_v_4H.html)     1        -     -     1     u11-14

 FSUB (vector, 8H)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/FSUB_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FSUB_v_8H.html)     1        -     -     1     u11-14

 FSUB (vector, 2S)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/FSUB_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FSUB_v_2S.html)     1        -     -     1     u11-14

 FSUB (vector, 4S)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/FSUB_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FSUB_v_4S.html)     1        -     -     1     u11-14

 FSUB (vector, 2D)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/FSUB_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FSUB_v_2D.html)     1        -     -     1     u11-14

 FSUB (scalar, H)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/FSUB_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FSUB_s_H.html)     1        -     -     1     u11-14

 FSUB (scalar, S)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/FSUB_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FSUB_s_S.html)     1        -     -     1     u11-14

 FSUB (scalar, D)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/FSUB_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/FSUB_s_D.html)     1        -     -     1     u11-14

INS (element)                             2          0.25     1        -     -     1     u11-14

 INS (element, B)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/INS_el_B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/INS_el_B.html)     1        -     -     1     u11-14

 INS (element, H)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/INS_el_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/INS_el_H.html)     1        -     -     1     u11-14

 INS (element, S)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/INS_el_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/INS_el_S.html)     1        -     -     1     u11-14

 INS (element, D)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/INS_el_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/INS_el_D.html)     1        -     -     1     u11-14

INS (general)                             \[2;≤12\]    0.376    2        -     1     1

 INS (general, B)                         [\[2;≤12\]](https://dougallj.github.io/applecpu/measurements/firestorm/INS_general_B.html)    [0.376](https://dougallj.github.io/applecpu/measurements/firestorm/INS_general_B.html)    2        -     1     1

 INS (general, H)                         [\[2;≤12\]](https://dougallj.github.io/applecpu/measurements/firestorm/INS_general_H.html)    [0.376](https://dougallj.github.io/applecpu/measurements/firestorm/INS_general_H.html)    2        -     1     1

 INS (general, S)                         [\[2;≤12\]](https://dougallj.github.io/applecpu/measurements/firestorm/INS_general_S.html)    [0.376](https://dougallj.github.io/applecpu/measurements/firestorm/INS_general_S.html)    2        -     1     1

 INS (general, D)                         [\[2;≤12\]](https://dougallj.github.io/applecpu/measurements/firestorm/INS_general_D.html)    [0.376](https://dougallj.github.io/applecpu/measurements/firestorm/INS_general_D.html)    2        -     1     1

LD1 (multiple, 1 reg)                                0.333    1        -     1     -     u8-10

 LD1 (multiple, 1 reg, 8B)                [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_1_reg_8B.html)           [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_1_reg_8B.html)    1        -     1     -     u8-10

 LD1 (multiple, 1 reg, 4H)                [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_1_reg_4H.html)           [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_1_reg_4H.html)    1        -     1     -     u8-10

 LD1 (multiple, 1 reg, 2S)                [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_1_reg_2S.html)           [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_1_reg_2S.html)    1        -     1     -     u8-10

 LD1 (multiple, 1 reg, 1D)                [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_1_reg_1D.html)           [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_1_reg_1D.html)    1        -     1     -     u8-10

 LD1 (multiple, 1 reg, 16B)               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_1_reg_16B.html)           [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_1_reg_16B.html)    1        -     1     -     u8-10

 LD1 (multiple, 1 reg, 8H)                [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_1_reg_8H.html)           [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_1_reg_8H.html)    1        -     1     -     u8-10

 LD1 (multiple, 1 reg, 4S)                [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_1_reg_4S.html)           [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_1_reg_4S.html)    1        -     1     -     u8-10

 LD1 (multiple, 1 reg, 2D)                [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_1_reg_2D.html)           [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_1_reg_2D.html)    1        -     1     -     u8-10

LD1 (multiple, 2 regs, half)                         0.333    2        -     1     -     u8-10

 LD1 (multiple, 2 regs, 8B)               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_2_regs_8B.html)           [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_2_regs_8B.html)    2        -     1     -     u8-10

 LD1 (multiple, 2 regs, 4H)               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_2_regs_4H.html)           [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_2_regs_4H.html)    2        -     1     -     u8-10

 LD1 (multiple, 2 regs, 2S)               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_2_regs_2S.html)           [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_2_regs_2S.html)    2        -     1     -     u8-10

 LD1 (multiple, 2 regs, 1D)               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_2_regs_1D.html)           [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_2_regs_1D.html)    2        -     1     -     u8-10

LD1 (multiple, 2 regs, full)                         0.667    2        -     2     -     2\*u8-10

 LD1 (multiple, 2 regs, 16B)              [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_2_regs_16B.html)           [0.667](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_2_regs_16B.html)    2        -     2     -     2\*u8-10

 LD1 (multiple, 2 regs, 8H)               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_2_regs_8H.html)           [0.667](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_2_regs_8H.html)    2        -     2     -     2\*u8-10

 LD1 (multiple, 2 regs, 4S)               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_2_regs_4S.html)           [0.667](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_2_regs_4S.html)    2        -     2     -     2\*u8-10

 LD1 (multiple, 2 regs, 2D)               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_2_regs_2D.html)           [0.667](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_2_regs_2D.html)    2        -     2     -     2\*u8-10

LD1 (multiple, 3 regs, half)                         0.667    3        -     2     -     2\*u8-10

 LD1 (multiple, 3 regs, 8B)               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_3_regs_8B.html)           [0.667](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_3_regs_8B.html)    3        -     2     -     2\*u8-10

 LD1 (multiple, 3 regs, 4H)               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_3_regs_4H.html)           [0.667](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_3_regs_4H.html)    3        -     2     -     2\*u8-10

 LD1 (multiple, 3 regs, 2S)               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_3_regs_2S.html)           [0.667](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_3_regs_2S.html)    3        -     2     -     2\*u8-10

 LD1 (multiple, 3 regs, 1D)               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_3_regs_1D.html)           [0.667](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_3_regs_1D.html)    3        -     2     -     2\*u8-10

LD1 (multiple, 3 regs, full)                         1        3        -     3     -     3\*u8-10

 LD1 (multiple, 3 regs, 16B)              [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_3_regs_16B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_3_regs_16B.html)        3        -     3     -     3\*u8-10

 LD1 (multiple, 3 regs, 8H)               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_3_regs_8H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_3_regs_8H.html)        3        -     3     -     3\*u8-10

 LD1 (multiple, 3 regs, 4S)               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_3_regs_4S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_3_regs_4S.html)        3        -     3     -     3\*u8-10

 LD1 (multiple, 3 regs, 2D)               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_3_regs_2D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_3_regs_2D.html)        3        -     3     -     3\*u8-10

LD1 (multiple, 4 regs, half)                         1        4        -     2     -

 LD1 (multiple, 4 regs, 8B)               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_4_regs_8B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_4_regs_8B.html)        4        -     2     -

 LD1 (multiple, 4 regs, 4H)               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_4_regs_4H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_4_regs_4H.html)        4        -     2     -

 LD1 (multiple, 4 regs, 2S)               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_4_regs_2S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_4_regs_2S.html)        4        -     2     -

 LD1 (multiple, 4 regs, 1D)               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_4_regs_1D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_4_regs_1D.html)        4        -     2     -

LD1 (multiple, 4 regs, full)                         1.333    4        -     4     -     4\*u8-10

 LD1 (multiple, 4 regs, 16B)              [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_4_regs_16B.html)           [1.333](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_4_regs_16B.html)    4        -     4     -     4\*u8-10

 LD1 (multiple, 4 regs, 8H)               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_4_regs_8H.html)           [1.333](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_4_regs_8H.html)    4        -     4     -     4\*u8-10

 LD1 (multiple, 4 regs, 4S)               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_4_regs_4S.html)           [1.333](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_4_regs_4S.html)    4        -     4     -     4\*u8-10

 LD1 (multiple, 4 regs, 2D)               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_4_regs_2D.html)           [1.333](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_4_regs_2D.html)    4        -     4     -     4\*u8-10

LD1 (multiple, post-index, 1 reg, half)              1        1        1     1     -

 LD1 (multiple, post-index, 1 reg, 8B)    [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_1_reg_8B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_1_reg_8B.html)        1        1     1     -

 LD1 (multiple, post-index, 1 reg, 4H)    [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_1_reg_4H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_1_reg_4H.html)        1        1     1     -

 LD1 (multiple, post-index, 1 reg, 2S)    [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_1_reg_2S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_1_reg_2S.html)        1        1     1     -

 LD1 (multiple, post-index, 1 reg, 1D)    [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_1_reg_1D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_1_reg_1D.html)        1        1     1     -

LD1 (multiple, post-index, 1 reg, full)              1        1        1     1     -

 LD1 (multiple, post-index, 1 reg, 16B)   [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_1_reg_16B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_1_reg_16B.html)        1        1     1     -

 LD1 (multiple, post-index, 1 reg, 8H)    [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_1_reg_8H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_1_reg_8H.html)        1        1     1     -

 LD1 (multiple, post-index, 1 reg, 4S)    [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_1_reg_4S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_1_reg_4S.html)        1        1     1     -

 LD1 (multiple, post-index, 1 reg, 2D)    [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_1_reg_2D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_1_reg_2D.html)        1        1     1     -

LD1 (multiple, post-index, 2 regs, half)             1        2        1     1     -

 LD1 (multiple, post-index, 2 regs, 8B)   [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_2_regs_8B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_2_regs_8B.html)        2        1     1     -

 LD1 (multiple, post-index, 2 regs, 4H)   [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_2_regs_4H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_2_regs_4H.html)        2        1     1     -

 LD1 (multiple, post-index, 2 regs, 2S)   [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_2_regs_2S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_2_regs_2S.html)        2        1     1     -

 LD1 (multiple, post-index, 2 regs, 1D)   [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_2_regs_1D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_2_regs_1D.html)        2        1     1     -

LD1 (multiple, post-index, 2 regs, full)             1        2        1     2     -

 LD1 (multiple, post-index, 2 regs, 16B)  [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_2_regs_16B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_2_regs_16B.html)        2        1     2     -

 LD1 (multiple, post-index, 2 regs, 8H)   [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_2_regs_8H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_2_regs_8H.html)        2        1     2     -

 LD1 (multiple, post-index, 2 regs, 4S)   [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_2_regs_4S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_2_regs_4S.html)        2        1     2     -

 LD1 (multiple, post-index, 2 regs, 2D)   [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_2_regs_2D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_2_regs_2D.html)        2        1     2     -

LD1 (multiple, post-index, 3 regs, half)             1        3        1     2     -

 LD1 (multiple, post-index, 3 regs, 8B)   [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_3_regs_8B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_3_regs_8B.html)        3        1     2     -

 LD1 (multiple, post-index, 3 regs, 4H)   [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_3_regs_4H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_3_regs_4H.html)        3        1     2     -

 LD1 (multiple, post-index, 3 regs, 2S)   [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_3_regs_2S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_3_regs_2S.html)        3        1     2     -

 LD1 (multiple, post-index, 3 regs, 1D)   [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_3_regs_1D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_3_regs_1D.html)        3        1     2     -

LD1 (multiple, post-index, 3 regs, full)             1        3        1     3     -

 LD1 (multiple, post-index, 3 regs, 16B)  [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_3_regs_16B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_3_regs_16B.html)        3        1     3     -

 LD1 (multiple, post-index, 3 regs, 8H)   [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_3_regs_8H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_3_regs_8H.html)        3        1     3     -

 LD1 (multiple, post-index, 3 regs, 4S)   [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_3_regs_4S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_3_regs_4S.html)        3        1     3     -

 LD1 (multiple, post-index, 3 regs, 2D)   [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_3_regs_2D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_3_regs_2D.html)        3        1     3     -

LD1 (multiple, post-index, 4 regs, half)             1        4        1     2     -

 LD1 (multiple, post-index, 4 regs, 8B)   [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_4_regs_8B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_4_regs_8B.html)        4        1     2     -

 LD1 (multiple, post-index, 4 regs, 4H)   [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_4_regs_4H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_4_regs_4H.html)        4        1     2     -

 LD1 (multiple, post-index, 4 regs, 2S)   [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_4_regs_2S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_4_regs_2S.html)        4        1     2     -

 LD1 (multiple, post-index, 4 regs, 1D)   [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_4_regs_1D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_4_regs_1D.html)        4        1     2     -

LD1 (multiple, post-index, 4 regs, full)             1.333    4        1     4     -

 LD1 (multiple, post-index, 4 regs, 16B)  [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_4_regs_16B.html)           [1.333](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_4_regs_16B.html)    4        1     4     -

 LD1 (multiple, post-index, 4 regs, 8H)   [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_4_regs_8H.html)           [1.333](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_4_regs_8H.html)    4        1     4     -

 LD1 (multiple, post-index, 4 regs, 4S)   [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_4_regs_4S.html)           [1.333](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_4_regs_4S.html)    4        1     4     -

 LD1 (multiple, post-index, 4 regs, 2D)   [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_4_regs_2D.html)           [1.333](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_multi_post_4_regs_2D.html)    4        1     4     -

LD1 (single)                                         2        2        -     1     1

 LD1 (single, B)                          [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_single_B.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_single_B.html)        2        -     1     1

 LD1 (single, H)                          [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_single_H.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_single_H.html)        2        -     1     1

 LD1 (single, S)                          [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_single_S.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_single_S.html)        2        -     1     1

 LD1 (single, D)                          [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_single_D.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_single_D.html)        2        -     1     1

LD1 (single, post-index)                             2        2        1     1     1

 LD1 (single, post-index, B)              [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_single_post_B.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_single_post_B.html)        2        1     1     1

 LD1 (single, post-index, H)              [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_single_post_H.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_single_post_H.html)        2        1     1     1

 LD1 (single, post-index, S)              [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_single_post_S.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_single_post_S.html)        2        1     1     1

 LD1 (single, post-index, D)              [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_single_post_D.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD1_single_post_D.html)        2        1     1     1

LD1R                                                 0.333    2        -     1     1     u8-10, u11-14?

 LD1R (8B)                                [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_8B.html)           [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_8B.html)    2        -     1     1     u8-10, u11-14?

 LD1R (4H)                                [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_4H.html)           [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_4H.html)    2        -     1     1     u8-10, u11-14?

 LD1R (2S)                                [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_2S.html)           [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_2S.html)    2        -     1     1     u8-10, u11-14?

 LD1R (1D)                                [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_1D.html)           [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_1D.html)    2        -     1     1     u8-10, u11-14?

 LD1R (16B)                               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_16B.html)           [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_16B.html)    2        -     1     1     u8-10, u11-14?

 LD1R (8H)                                [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_8H.html)           [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_8H.html)    2        -     1     1     u8-10, u11-14?

 LD1R (4S)                                [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_4S.html)           [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_4S.html)    2        -     1     1     u8-10, u11-14?

 LD1R (2D)                                [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_2D.html)           [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_2D.html)    2        -     1     1     u8-10, u11-14?

LD1R (post-index)                                    1        2        1     1     1

 LD1R (post-index, 8B)                    [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_post_8B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_post_8B.html)        2        1     1     1

 LD1R (post-index, 4H)                    [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_post_4H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_post_4H.html)        2        1     1     1

 LD1R (post-index, 2S)                    [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_post_2S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_post_2S.html)        2        1     1     1

 LD1R (post-index, 1D)                    [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_post_1D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_post_1D.html)        2        1     1     1

 LD1R (post-index, 16B)                   [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_post_16B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_post_16B.html)        2        1     1     1

 LD1R (post-index, 8H)                    [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_post_8H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_post_8H.html)        2        1     1     1

 LD1R (post-index, 4S)                    [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_post_4S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_post_4S.html)        2        1     1     1

 LD1R (post-index, 2D)                    [](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_post_2D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD1R_post_2D.html)        2        1     1     1

LD2 (multiple, half)                                 0.5      3        -     1     2

 LD2 (multiple, 8B)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_multi_8B.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_multi_8B.html)      3        -     1     2

 LD2 (multiple, 4H)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_multi_4H.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_multi_4H.html)      3        -     1     2

 LD2 (multiple, 2S)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_multi_2S.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_multi_2S.html)      3        -     1     2

LD2 (multiple, full)                                 1        4        -     2     2

 LD2 (multiple, 16B)                      [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_multi_16B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_multi_16B.html)        4        -     2     2

 LD2 (multiple, 8H)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_multi_8H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_multi_8H.html)        4        -     2     2

 LD2 (multiple, 4S)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_multi_4S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_multi_4S.html)        4        -     2     2

 LD2 (multiple, 2D)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_multi_2D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_multi_2D.html)        4        -     2     2

LD2 (multiple, post-index, half)                     1        3        1     1     2

 LD2 (multiple, post-index, 8B)           [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_multi_post_8B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_multi_post_8B.html)        3        1     1     2

 LD2 (multiple, post-index, 4H)           [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_multi_post_4H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_multi_post_4H.html)        3        1     1     2

 LD2 (multiple, post-index, 2S)           [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_multi_post_2S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_multi_post_2S.html)        3        1     1     2

LD2 (multiple, post-index, full)                     1        4        1     2     2

 LD2 (multiple, post-index, 16B)          [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_multi_post_16B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_multi_post_16B.html)        4        1     2     2

 LD2 (multiple, post-index, 8H)           [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_multi_post_8H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_multi_post_8H.html)        4        1     2     2

 LD2 (multiple, post-index, 4S)           [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_multi_post_4S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_multi_post_4S.html)        4        1     2     2

 LD2 (multiple, post-index, 2D)           [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_multi_post_2D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_multi_post_2D.html)        4        1     2     2

LD2 (single)                                         0.626    3        -     1     2

 LD2 (single, B)                          [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_single_B.html)           [0.626](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_single_B.html)    3        -     1     2

 LD2 (single, H)                          [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_single_H.html)           [0.626](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_single_H.html)    3        -     1     2

 LD2 (single, S)                          [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_single_S.html)           [0.626](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_single_S.html)    3        -     1     2

 LD2 (single, D)                          [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_single_D.html)           [0.626](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_single_D.html)    3        -     1     2

LD2 (single, post-index)                             1        3        1     1     2

 LD2 (single, post-index, B)              [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_single_post_B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_single_post_B.html)        3        1     1     2

 LD2 (single, post-index, H)              [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_single_post_H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_single_post_H.html)        3        1     1     2

 LD2 (single, post-index, S)              [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_single_post_S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_single_post_S.html)        3        1     1     2

 LD2 (single, post-index, D)              [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_single_post_D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD2_single_post_D.html)        3        1     1     2

LD2R                                                 0.5      3        -     1     2

 LD2R (8B)                                [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_8B.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_8B.html)      3        -     1     2

 LD2R (16B)                               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_16B.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_16B.html)      3        -     1     2

 LD2R (4H)                                [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_4H.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_4H.html)      3        -     1     2

 LD2R (8H)                                [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_8H.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_8H.html)      3        -     1     2

 LD2R (2S)                                [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_2S.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_2S.html)      3        -     1     2

 LD2R (4S)                                [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_4S.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_4S.html)      3        -     1     2

 LD2R (1D)                                [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_1D.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_1D.html)      3        -     1     2

 LD2R (2D)                                [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_2D.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_2D.html)      3        -     1     2

LD2R (post-index)                                    1        3        1     1     2

 LD2R (post-index, 8B)                    [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_post_8B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_post_8B.html)        3        1     1     2

 LD2R (post-index, 16B)                   [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_post_16B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_post_16B.html)        3        1     1     2

 LD2R (post-index, 4H)                    [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_post_4H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_post_4H.html)        3        1     1     2

 LD2R (post-index, 8H)                    [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_post_8H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_post_8H.html)        3        1     1     2

 LD2R (post-index, 2S)                    [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_post_2S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_post_2S.html)        3        1     1     2

 LD2R (post-index, 4S)                    [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_post_4S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_post_4S.html)        3        1     1     2

 LD2R (post-index, 1D)                    [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_post_1D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_post_1D.html)        3        1     1     2

 LD2R (post-index, 2D)                    [](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_post_2D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD2R_post_2D.html)        3        1     1     2

LD3 (multiple, half)                                 1        5        -     2     3

 LD3 (multiple, 8B)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_multi_8B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_multi_8B.html)        5        -     2     3

 LD3 (multiple, 4H)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_multi_4H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_multi_4H.html)        5        -     2     3

 LD3 (multiple, 2S)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_multi_2S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_multi_2S.html)        5        -     2     3

LD3 (multiple, full)                                 1        6        -     3     3

 LD3 (multiple, 16B)                      [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_multi_16B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_multi_16B.html)        6        -     3     3

 LD3 (multiple, 8H)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_multi_8H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_multi_8H.html)        6        -     3     3

 LD3 (multiple, 4S)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_multi_4S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_multi_4S.html)        6        -     3     3

 LD3 (multiple, 2D)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_multi_2D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_multi_2D.html)        6        -     3     3

LD3 (multiple, post-index, half)                     1        5        1     2     3

 LD3 (multiple, post-index, 8B)           [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_multi_post_8B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_multi_post_8B.html)        5        1     2     3

 LD3 (multiple, post-index, 4H)           [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_multi_post_4H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_multi_post_4H.html)        5        1     2     3

 LD3 (multiple, post-index, 2S)           [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_multi_post_2S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_multi_post_2S.html)        5        1     2     3

LD3 (multiple, post-index, full)                     1        6        1     3     3

 LD3 (multiple, post-index, 16B)          [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_multi_post_16B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_multi_post_16B.html)        6        1     3     3

 LD3 (multiple, post-index, 8H)           [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_multi_post_8H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_multi_post_8H.html)        6        1     3     3

 LD3 (multiple, post-index, 4S)           [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_multi_post_4S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_multi_post_4S.html)        6        1     3     3

 LD3 (multiple, post-index, 2D)           [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_multi_post_2D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_multi_post_2D.html)        6        1     3     3

LD3 (single, B)                           [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_single_B.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_single_B.html)        4        -     1     3

LD3 (single, H)                           [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_single_H.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_single_H.html)        4        -     1     3

LD3 (single, S)                           [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_single_S.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_single_S.html)        4        -     1     3

LD3 (single, D)                           [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_single_D.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_single_D.html)        5        -     2     3

LD3 (single, post-index, B)               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_single_post_B.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_single_post_B.html)        4        1     1     3

LD3 (single, post-index, H)               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_single_post_H.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_single_post_H.html)        4        1     1     3

LD3 (single, post-index, S)               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_single_post_S.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_single_post_S.html)        4        1     1     3

LD3 (single, post-index, D)               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_single_post_D.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD3_single_post_D.html)        5        1     2     3

LD3R (8B)                                 [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_8B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_8B.html)        4        -     1     3

LD3R (16B)                                [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_16B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_16B.html)        4        -     1     3

LD3R (4H)                                 [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_4H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_4H.html)        4        -     1     3

LD3R (8H)                                 [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_8H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_8H.html)        4        -     1     3

LD3R (2S)                                 [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_2S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_2S.html)        4        -     1     3

LD3R (4S)                                 [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_4S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_4S.html)        4        -     1     3

LD3R (1D)                                 [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_1D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_1D.html)        5        -     2     3

LD3R (2D)                                 [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_2D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_2D.html)        5        -     2     3

LD3R (post-index, 8B)                     [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_post_8B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_post_8B.html)        4        1     1     3

LD3R (post-index, 16B)                    [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_post_16B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_post_16B.html)        4        1     1     3

LD3R (post-index, 4H)                     [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_post_4H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_post_4H.html)        4        1     1     3

LD3R (post-index, 8H)                     [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_post_8H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_post_8H.html)        4        1     1     3

LD3R (post-index, 2S)                     [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_post_2S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_post_2S.html)        4        1     1     3

LD3R (post-index, 4S)                     [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_post_4S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_post_4S.html)        4        1     1     3

LD3R (post-index, 1D)                     [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_post_1D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_post_1D.html)        5        1     2     3

LD3R (post-index, 2D)                     [](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_post_2D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD3R_post_2D.html)        5        1     2     3

LD4 (multiple, half)                                 1        6        -     2     4

 LD4 (multiple, 8B)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_multi_8B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_multi_8B.html)        6        -     2     4

 LD4 (multiple, 4H)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_multi_4H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_multi_4H.html)        6        -     2     4

 LD4 (multiple, 2S)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_multi_2S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_multi_2S.html)        6        -     2     4

LD4 (multiple, full)                                 2        12       -     4     8

 LD4 (multiple, 16B)                      [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_multi_16B.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_multi_16B.html)        12       -     4     8

 LD4 (multiple, 8H)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_multi_8H.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_multi_8H.html)        12       -     4     8

 LD4 (multiple, 4S)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_multi_4S.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_multi_4S.html)        12       -     4     8

 LD4 (multiple, 2D)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_multi_2D.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_multi_2D.html)        12       -     4     8

LD4 (multiple, post-index, half)                     1        6        1     2     4

 LD4 (multiple, post-index, 8B)           [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_multi_post_8B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_multi_post_8B.html)        6        1     2     4

 LD4 (multiple, post-index, 4H)           [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_multi_post_4H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_multi_post_4H.html)        6        1     2     4

 LD4 (multiple, post-index, 2S)           [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_multi_post_2S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_multi_post_2S.html)        6        1     2     4

LD4 (multiple, post-index, full)                     2        12       1     4     8

 LD4 (multiple, post-index, 16B)          [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_multi_post_16B.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_multi_post_16B.html)        12       1     4     8

 LD4 (multiple, post-index, 8H)           [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_multi_post_8H.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_multi_post_8H.html)        12       1     4     8

 LD4 (multiple, post-index, 4S)           [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_multi_post_4S.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_multi_post_4S.html)        12       1     4     8

 LD4 (multiple, post-index, 2D)           [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_multi_post_2D.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_multi_post_2D.html)        12       1     4     8

LD4 (single, B)                           [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_single_B.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_single_B.html)        5        -     1     4

LD4 (single, H)                           [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_single_H.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_single_H.html)        5        -     1     4

LD4 (single, S)                           [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_single_S.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_single_S.html)        5        -     1     4

LD4 (single, D)                           [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_single_D.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_single_D.html)        6        -     2     4

LD4 (single, post-index, B)               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_single_post_B.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_single_post_B.html)        5        1     1     4

LD4 (single, post-index, H)               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_single_post_H.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_single_post_H.html)        5        1     1     4

LD4 (single, post-index, S)               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_single_post_S.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_single_post_S.html)        5        1     1     4

LD4 (single, post-index, D)               [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_single_post_D.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/LD4_single_post_D.html)        6        1     2     4

LD4R (8B)                                 [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_8B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_8B.html)        5        -     1     4

LD4R (16B)                                [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_16B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_16B.html)        5        -     1     4

LD4R (4H)                                 [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_4H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_4H.html)        5        -     1     4

LD4R (8H)                                 [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_8H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_8H.html)        5        -     1     4

LD4R (2S)                                 [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_2S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_2S.html)        5        -     1     4

LD4R (4S)                                 [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_4S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_4S.html)        5        -     1     4

LD4R (1D)                                 [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_1D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_1D.html)        6        -     2     4

LD4R (2D)                                 [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_2D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_2D.html)        6        -     2     4

LD4R (post-index, 8B)                     [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_post_8B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_post_8B.html)        5        1     1     4

LD4R (post-index, 16B)                    [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_post_16B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_post_16B.html)        5        1     1     4

LD4R (post-index, 4H)                     [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_post_4H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_post_4H.html)        5        1     1     4

LD4R (post-index, 8H)                     [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_post_8H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_post_8H.html)        5        1     1     4

LD4R (post-index, 2S)                     [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_post_2S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_post_2S.html)        5        1     1     4

LD4R (post-index, 4S)                     [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_post_4S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_post_4S.html)        5        1     1     4

LD4R (post-index, 1D)                     [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_post_1D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_post_1D.html)        6        1     2     4

LD4R (post-index, 2D)                     [](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_post_2D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/LD4R_post_2D.html)        6        1     2     4

LDNP (S)                                  [](https://dougallj.github.io/applecpu/measurements/firestorm/LDNP_S.html)           [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDNP_S.html)    2        -     1     -     u8-10

LDNP (D)                                  [](https://dougallj.github.io/applecpu/measurements/firestorm/LDNP_D.html)           [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDNP_D.html)    2        -     1     -     u8-10

LDNP (Q)                                  [](https://dougallj.github.io/applecpu/measurements/firestorm/LDNP_Q.html)           [0.667](https://dougallj.github.io/applecpu/measurements/firestorm/LDNP_Q.html)    2        -     2     -     2\*u8-10

LDNP (signed offset, S)                   [](https://dougallj.github.io/applecpu/measurements/firestorm/LDNP_signed_off_S.html)           [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDNP_signed_off_S.html)    2        -     1     -     u8-10

LDNP (signed offset, D)                   [](https://dougallj.github.io/applecpu/measurements/firestorm/LDNP_signed_off_D.html)           [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDNP_signed_off_D.html)    2        -     1     -     u8-10

LDNP (signed offset, Q)                   [](https://dougallj.github.io/applecpu/measurements/firestorm/LDNP_signed_off_Q.html)           [0.667](https://dougallj.github.io/applecpu/measurements/firestorm/LDNP_signed_off_Q.html)    2        -     2     -     2\*u8-10

LDP (S)                                   [≤9](https://dougallj.github.io/applecpu/measurements/firestorm/LDP_S.html)         [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDP_S.html)    2        -     1     -     u8-10

LDP (D)                                   [≤9](https://dougallj.github.io/applecpu/measurements/firestorm/LDP_D.html)         [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDP_D.html)    2        -     1     -     u8-10

LDP (Q)                                   [≤9](https://dougallj.github.io/applecpu/measurements/firestorm/LDP_Q.html)         [0.667](https://dougallj.github.io/applecpu/measurements/firestorm/LDP_Q.html)    2        -     2     -     2\*u8-10

LDP (post-index, S)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/LDP_post_S.html)           [0.377](https://dougallj.github.io/applecpu/measurements/firestorm/LDP_post_S.html)    2        1     1     -

LDP (post-index, D)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/LDP_post_D.html)           [0.376](https://dougallj.github.io/applecpu/measurements/firestorm/LDP_post_D.html)    2        1     1     -

LDP (post-index, Q)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/LDP_post_Q.html)           [0.715](https://dougallj.github.io/applecpu/measurements/firestorm/LDP_post_Q.html)    2        1     2     -

LDP (pre-index, S)                        [](https://dougallj.github.io/applecpu/measurements/firestorm/LDP_pre_S.html)           [0.378](https://dougallj.github.io/applecpu/measurements/firestorm/LDP_pre_S.html)    2        1     1     -

LDP (pre-index, D)                        [](https://dougallj.github.io/applecpu/measurements/firestorm/LDP_pre_D.html)           [0.376](https://dougallj.github.io/applecpu/measurements/firestorm/LDP_pre_D.html)    2        1     1     -

LDP (pre-index, Q)                        [](https://dougallj.github.io/applecpu/measurements/firestorm/LDP_pre_Q.html)           [0.716](https://dougallj.github.io/applecpu/measurements/firestorm/LDP_pre_Q.html)    2        1     2     -

LDP (signed offset, S)                    [≤9](https://dougallj.github.io/applecpu/measurements/firestorm/LDP_signed_off_S.html)         [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDP_signed_off_S.html)    2        -     1     -     u8-10

LDP (signed offset, D)                    [≤9](https://dougallj.github.io/applecpu/measurements/firestorm/LDP_signed_off_D.html)         [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDP_signed_off_D.html)    2        -     1     -     u8-10

LDP (signed offset, Q)                    [≤9](https://dougallj.github.io/applecpu/measurements/firestorm/LDP_signed_off_Q.html)         [0.667](https://dougallj.github.io/applecpu/measurements/firestorm/LDP_signed_off_Q.html)    2        -     2     -     2\*u8-10

LDR                                       ≤9         0.333    1        -     1     -     u8-10

 LDR (S)                                  [≤9](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_S.html)         [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_S.html)    1        -     1     -     u8-10

 LDR (D)                                  [≤9](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_D.html)         [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_D.html)    1        -     1     -     u8-10

 LDR (Q)                                  [≤9](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_Q.html)         [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_Q.html)    1        -     1     -     u8-10

LDR (post-index, S)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_post_S.html)           [0.364](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_post_S.html)    1        1     1     -

LDR (post-index, D)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_post_D.html)           [0.366](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_post_D.html)    1        1     1     -

LDR (post-index, Q)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_post_Q.html)           [0.377](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_post_Q.html)    1        1     1     -

LDR (pre-index, S)                        [](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_pre_S.html)           [0.367](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_pre_S.html)    1        1     1     -

LDR (pre-index, D)                        [](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_pre_D.html)           [0.367](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_pre_D.html)    1        1     1     -

LDR (pre-index, Q)                        [](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_pre_Q.html)           [0.378](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_pre_Q.html)    1        1     1     -

LDR (unsigned offset)                     ≤9         0.333    1        -     1     -     u8-10

 LDR (unsigned offset, S)                 [≤9](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_unsigned_off_S.html)         [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_unsigned_off_S.html)    1        -     1     -     u8-10

 LDR (unsigned offset, D)                 [≤9](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_unsigned_off_D.html)         [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_unsigned_off_D.html)    1        -     1     -     u8-10

 LDR (unsigned offset, Q)                 [≤9](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_unsigned_off_Q.html)         [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_unsigned_off_Q.html)    1        -     1     -     u8-10

LDR (literal)                                        0.333    1        -     1     -     u8-10

 LDR (literal, S)                         [](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_literal_S.html)           [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_literal_S.html)    1        -     1     -     u8-10

 LDR (literal, D)                         [](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_literal_D.html)           [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_literal_D.html)    1        -     1     -     u8-10

 LDR (literal, Q)                         [](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_literal_Q.html)           [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_literal_Q.html)    1        -     1     -     u8-10

LDR (register, S)                         [≤9](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_reg_S.html)         [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_reg_S.html)    1        -     1     -     u8-10

LDR (register, D)                         [≤9](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_reg_D.html)         [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_reg_D.html)    1        -     1     -     u8-10

LDR (register, Q)                         [≤9](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_reg_Q.html)         [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_reg_Q.html)    1        -     1     -     u8-10

LDR (register, uxtw, S)                   [≤9](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_reg_uxtw_S.html)         [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_reg_uxtw_S.html)    1        -     1     -     u8-10

LDR (register, uxtw, D)                   [≤9](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_reg_uxtw_D.html)         [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_reg_uxtw_D.html)    1        -     1     -     u8-10

LDR (register, uxtw, Q)                   [≤9](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_reg_uxtw_Q.html)         [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_reg_uxtw_Q.html)    1        -     1     -     u8-10

LDR (register, sxtw, S)                   [≤9](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_reg_sxtw_S.html)         [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_reg_sxtw_S.html)    1        -     1     -     u8-10

LDR (register, sxtw, D)                   [≤9](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_reg_sxtw_D.html)         [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_reg_sxtw_D.html)    1        -     1     -     u8-10

LDR (register, sxtw, Q)                   [≤9](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_reg_sxtw_Q.html)         [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_reg_sxtw_Q.html)    1        -     1     -     u8-10

LDR (register, lsl, S)                    [≤9](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_reg_lsl_S.html)         [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_reg_lsl_S.html)    1        -     1     -     u8-10

LDR (register, lsl, D)                    [≤9](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_reg_lsl_D.html)         [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_reg_lsl_D.html)    1        -     1     -     u8-10

LDR (register, lsl, Q)                    [\[≤11;≤9\]](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_reg_lsl_Q.html)   [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDR_reg_lsl_Q.html)    2        1     1     -     u1-6?, u8-10

LDUR                                                 0.333    1        -     1     -     u8-10

 LDUR (S)                                 [](https://dougallj.github.io/applecpu/measurements/firestorm/LDUR_S.html)           [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDUR_S.html)    1        -     1     -     u8-10

 LDUR (D)                                 [](https://dougallj.github.io/applecpu/measurements/firestorm/LDUR_D.html)           [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDUR_D.html)    1        -     1     -     u8-10

 LDUR (Q)                                 [](https://dougallj.github.io/applecpu/measurements/firestorm/LDUR_Q.html)           [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/LDUR_Q.html)    1        -     1     -     u8-10

MLA                                       3          0.25     1        -     -     1     u11-14

 MLA (by element, 4H)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/MLA_by_el_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MLA_by_el_4H.html)     1        -     -     1     u11-14

 MLA (by element, 8H)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/MLA_by_el_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MLA_by_el_8H.html)     1        -     -     1     u11-14

 MLA (by element, 2S)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/MLA_by_el_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MLA_by_el_2S.html)     1        -     -     1     u11-14

 MLA (by element, 4S)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/MLA_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MLA_by_el_4S.html)     1        -     -     1     u11-14

 MLA (vector, 8B)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/MLA_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MLA_v_8B.html)     1        -     -     1     u11-14

 MLA (vector, 16B)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/MLA_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MLA_v_16B.html)     1        -     -     1     u11-14

 MLA (vector, 4H)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/MLA_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MLA_v_4H.html)     1        -     -     1     u11-14

 MLA (vector, 8H)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/MLA_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MLA_v_8H.html)     1        -     -     1     u11-14

 MLA (vector, 2S)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/MLA_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MLA_v_2S.html)     1        -     -     1     u11-14

 MLA (vector, 4S)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/MLA_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MLA_v_4S.html)     1        -     -     1     u11-14

MLS                                       3          0.25     1        -     -     1     u11-14

 MLS (by element, 4H)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/MLS_by_el_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MLS_by_el_4H.html)     1        -     -     1     u11-14

 MLS (by element, 8H)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/MLS_by_el_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MLS_by_el_8H.html)     1        -     -     1     u11-14

 MLS (by element, 2S)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/MLS_by_el_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MLS_by_el_2S.html)     1        -     -     1     u11-14

 MLS (by element, 4S)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/MLS_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MLS_by_el_4S.html)     1        -     -     1     u11-14

 MLS (vector, 8B)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/MLS_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MLS_v_8B.html)     1        -     -     1     u11-14

 MLS (vector, 16B)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/MLS_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MLS_v_16B.html)     1        -     -     1     u11-14

 MLS (vector, 4H)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/MLS_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MLS_v_4H.html)     1        -     -     1     u11-14

 MLS (vector, 8H)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/MLS_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MLS_v_8H.html)     1        -     -     1     u11-14

 MLS (vector, 2S)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/MLS_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MLS_v_2S.html)     1        -     -     1     u11-14

 MLS (vector, 4S)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/MLS_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MLS_v_4S.html)     1        -     -     1     u11-14

MOV (vector, 8B)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/MOV_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MOV_v_8B.html)     1        -     -     1     u11-14

MOV (vector, 16B)                         [0](https://dougallj.github.io/applecpu/measurements/firestorm/MOV_v_16B.html)          [0.125](https://dougallj.github.io/applecpu/measurements/firestorm/MOV_v_16B.html)    1        -     -     -     -

MOVI (zero)                                          0.125    1        -     -     -     -

 MOVI (vector, 4H, zero)                  [](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_4H_zero.html)           [0.125](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_4H_zero.html)    1        -     -     -     -

 MOVI (vector, 8H, zero)                  [](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_8H_zero.html)           [0.125](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_8H_zero.html)    1        -     -     -     -

 MOVI (vector, 2S, zero)                  [](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_2S_zero.html)           [0.125](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_2S_zero.html)    1        -     -     -     -

 MOVI (vector, 4S, zero)                  [](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_4S_zero.html)           [0.125](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_4S_zero.html)    1        -     -     -     -

MOVI                                                 0.25     1        -     -     1     u11-14

 MOVI (vector, 4H)                        [](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_4H.html)           [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_4H.html)     1        -     -     1     u11-14

 MOVI (vector, 8H)                        [](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_8H.html)           [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_8H.html)     1        -     -     1     u11-14

 MOVI (vector, 2S)                        [](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_2S.html)           [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_2S.html)     1        -     -     1     u11-14

 MOVI (vector, 4S)                        [](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_4S.html)           [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_4S.html)     1        -     -     1     u11-14

 MOVI (vector, 4H, lsl)                   [](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_4H_lsl.html)           [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_4H_lsl.html)     1        -     -     1     u11-14

 MOVI (vector, 8H, lsl)                   [](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_8H_lsl.html)           [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_8H_lsl.html)     1        -     -     1     u11-14

 MOVI (vector, 2S, lsl)                   [](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_2S_lsl.html)           [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_2S_lsl.html)     1        -     -     1     u11-14

 MOVI (vector, 4S, lsl)                   [](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_4S_lsl.html)           [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_4S_lsl.html)     1        -     -     1     u11-14

 MOVI (vector, 2S, msl)                   [](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_2S_msl.html)           [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_2S_msl.html)     1        -     -     1     u11-14

 MOVI (vector, 4S, msl)                   [](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_4S_msl.html)           [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_4S_msl.html)     1        -     -     1     u11-14

 MOVI (vector, 64-bit, 2D)                [](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_64_2D.html)           [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_64_2D.html)     1        -     -     1     u11-14

 MOVI (vector, 64-bit, D)                 [](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_64_D.html)           [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MOVI_v_64_D.html)     1        -     -     1     u11-14

MUL                                       3          0.25     1        -     -     1     u11-14

 MUL (by element, 4H)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/MUL_by_el_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MUL_by_el_4H.html)     1        -     -     1     u11-14

 MUL (by element, 8H)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/MUL_by_el_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MUL_by_el_8H.html)     1        -     -     1     u11-14

 MUL (by element, 2S)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/MUL_by_el_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MUL_by_el_2S.html)     1        -     -     1     u11-14

 MUL (by element, 4S)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/MUL_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MUL_by_el_4S.html)     1        -     -     1     u11-14

 MUL (vector, 8B)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/MUL_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MUL_v_8B.html)     1        -     -     1     u11-14

 MUL (vector, 16B)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/MUL_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MUL_v_16B.html)     1        -     -     1     u11-14

 MUL (vector, 4H)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/MUL_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MUL_v_4H.html)     1        -     -     1     u11-14

 MUL (vector, 8H)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/MUL_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MUL_v_8H.html)     1        -     -     1     u11-14

 MUL (vector, 2S)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/MUL_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MUL_v_2S.html)     1        -     -     1     u11-14

 MUL (vector, 4S)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/MUL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MUL_v_4S.html)     1        -     -     1     u11-14

MVNI                                                 0.25     1        -     -     1     u11-14

 MVNI (vector, 4H)                        [](https://dougallj.github.io/applecpu/measurements/firestorm/MVNI_v_4H.html)           [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MVNI_v_4H.html)     1        -     -     1     u11-14

 MVNI (vector, 8H)                        [](https://dougallj.github.io/applecpu/measurements/firestorm/MVNI_v_8H.html)           [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MVNI_v_8H.html)     1        -     -     1     u11-14

 MVNI (vector, 2S)                        [](https://dougallj.github.io/applecpu/measurements/firestorm/MVNI_v_2S.html)           [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MVNI_v_2S.html)     1        -     -     1     u11-14

 MVNI (vector, 4S)                        [](https://dougallj.github.io/applecpu/measurements/firestorm/MVNI_v_4S.html)           [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MVNI_v_4S.html)     1        -     -     1     u11-14

 MVNI (vector, 4H, lsl)                   [](https://dougallj.github.io/applecpu/measurements/firestorm/MVNI_v_4H_lsl.html)           [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MVNI_v_4H_lsl.html)     1        -     -     1     u11-14

 MVNI (vector, 8H, lsl)                   [](https://dougallj.github.io/applecpu/measurements/firestorm/MVNI_v_8H_lsl.html)           [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MVNI_v_8H_lsl.html)     1        -     -     1     u11-14

 MVNI (vector, 2S, lsl)                   [](https://dougallj.github.io/applecpu/measurements/firestorm/MVNI_v_2S_lsl.html)           [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MVNI_v_2S_lsl.html)     1        -     -     1     u11-14

 MVNI (vector, 4S, lsl)                   [](https://dougallj.github.io/applecpu/measurements/firestorm/MVNI_v_4S_lsl.html)           [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MVNI_v_4S_lsl.html)     1        -     -     1     u11-14

 MVNI (vector, 2S, msl)                   [](https://dougallj.github.io/applecpu/measurements/firestorm/MVNI_v_2S_msl.html)           [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MVNI_v_2S_msl.html)     1        -     -     1     u11-14

 MVNI (vector, 4S, msl)                   [](https://dougallj.github.io/applecpu/measurements/firestorm/MVNI_v_4S_msl.html)           [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/MVNI_v_4S_msl.html)     1        -     -     1     u11-14

NEG                                       2          0.25     1        -     -     1     u11-14

 NEG (vector, 8B)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/NEG_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/NEG_v_8B.html)     1        -     -     1     u11-14

 NEG (vector, 16B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/NEG_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/NEG_v_16B.html)     1        -     -     1     u11-14

 NEG (vector, 4H)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/NEG_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/NEG_v_4H.html)     1        -     -     1     u11-14

 NEG (vector, 8H)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/NEG_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/NEG_v_8H.html)     1        -     -     1     u11-14

 NEG (vector, 2S)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/NEG_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/NEG_v_2S.html)     1        -     -     1     u11-14

 NEG (vector, 4S)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/NEG_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/NEG_v_4S.html)     1        -     -     1     u11-14

 NEG (vector, 2D)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/NEG_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/NEG_v_2D.html)     1        -     -     1     u11-14

NOT                                       2          0.25     1        -     -     1     u11-14

 NOT (vector, 8B)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/NOT_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/NOT_v_8B.html)     1        -     -     1     u11-14

 NOT (vector, 16B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/NOT_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/NOT_v_16B.html)     1        -     -     1     u11-14

ORN                                       2          0.25     1        -     -     1     u11-14

 ORN (vector, 8B)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/ORN_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ORN_v_8B.html)     1        -     -     1     u11-14

 ORN (vector, 16B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/ORN_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ORN_v_16B.html)     1        -     -     1     u11-14

ORR                                       2          0.25     1        -     -     1     u11-14

 ORR (vector, immediate, 4H)              [2](https://dougallj.github.io/applecpu/measurements/firestorm/ORR_v_imm_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ORR_v_imm_4H.html)     1        -     -     1     u11-14

 ORR (vector, immediate, 8H)              [2](https://dougallj.github.io/applecpu/measurements/firestorm/ORR_v_imm_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ORR_v_imm_8H.html)     1        -     -     1     u11-14

 ORR (vector, immediate, 2S)              [2](https://dougallj.github.io/applecpu/measurements/firestorm/ORR_v_imm_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ORR_v_imm_2S.html)     1        -     -     1     u11-14

 ORR (vector, immediate, 4S)              [2](https://dougallj.github.io/applecpu/measurements/firestorm/ORR_v_imm_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ORR_v_imm_4S.html)     1        -     -     1     u11-14

 ORR (vector, 8B)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/ORR_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ORR_v_8B.html)     1        -     -     1     u11-14

 ORR (vector, 16B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/ORR_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ORR_v_16B.html)     1        -     -     1     u11-14

PMUL                                      3          0.25     1        -     -     1     u11-14

 PMUL (8B)                                [3](https://dougallj.github.io/applecpu/measurements/firestorm/PMUL_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/PMUL_8B.html)     1        -     -     1     u11-14

 PMUL (16B)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/PMUL_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/PMUL_16B.html)     1        -     -     1     u11-14

PMULL                                     3          0.25     1        -     -     1     u11-14

 PMULL (1Q)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/PMULL_1Q.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/PMULL_1Q.html)     1        -     -     1     u11-14

 PMULL (8H)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/PMULL_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/PMULL_8H.html)     1        -     -     1     u11-14

PMULL2                                    3          0.25     1        -     -     1     u11-14

 PMULL2 (1Q)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/PMULL2_1Q.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/PMULL2_1Q.html)     1        -     -     1     u11-14

 PMULL2 (8H)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/PMULL2_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/PMULL2_8H.html)     1        -     -     1     u11-14

PMULL + EOR                               3          0.25     2        -     -     1     u11-14

 PMULL + EOR (1Q)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/PMULL_EOR_1Q.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/PMULL_EOR_1Q.html)     2        -     -     1     u11-14

 PMULL + EOR (8H)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/PMULL_EOR_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/PMULL_EOR_8H.html)     2        -     -     1     u11-14

RADDHN                                    3          0.25     1        -     -     1     u11-14

 RADDHN (8H)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/RADDHN_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/RADDHN_8H.html)     1        -     -     1     u11-14

 RADDHN (4S)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/RADDHN_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/RADDHN_4S.html)     1        -     -     1     u11-14

 RADDHN (2D)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/RADDHN_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/RADDHN_2D.html)     1        -     -     1     u11-14

RADDHN2                                   3          0.25     1        -     -     1     u11-14

 RADDHN2 (8H)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/RADDHN2_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/RADDHN2_8H.html)     1        -     -     1     u11-14

 RADDHN2 (4S)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/RADDHN2_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/RADDHN2_4S.html)     1        -     -     1     u11-14

 RADDHN2 (2D)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/RADDHN2_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/RADDHN2_2D.html)     1        -     -     1     u11-14

RAX1                                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/RAX1.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/RAX1.html)     1        -     -     1     u11-14

RBIT                                      2          0.25     1        -     -     1     u11-14

 RBIT (vector, 8B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/RBIT_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/RBIT_v_8B.html)     1        -     -     1     u11-14

 RBIT (vector, 16B)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/RBIT_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/RBIT_v_16B.html)     1        -     -     1     u11-14

REV16                                     2          0.25     1        -     -     1     u11-14

 REV16 (vector, 8B)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/REV16_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/REV16_v_8B.html)     1        -     -     1     u11-14

 REV16 (vector, 16B)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/REV16_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/REV16_v_16B.html)     1        -     -     1     u11-14

REV32                                     2          0.25     1        -     -     1     u11-14

 REV32 (vector, 8B)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/REV32_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/REV32_v_8B.html)     1        -     -     1     u11-14

 REV32 (vector, 16B)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/REV32_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/REV32_v_16B.html)     1        -     -     1     u11-14

 REV32 (vector, 4H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/REV32_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/REV32_v_4H.html)     1        -     -     1     u11-14

 REV32 (vector, 8H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/REV32_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/REV32_v_8H.html)     1        -     -     1     u11-14

REV64                                     2          0.25     1        -     -     1     u11-14

 REV64 (vector, 8B)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/REV64_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/REV64_v_8B.html)     1        -     -     1     u11-14

 REV64 (vector, 16B)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/REV64_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/REV64_v_16B.html)     1        -     -     1     u11-14

 REV64 (vector, 4H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/REV64_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/REV64_v_4H.html)     1        -     -     1     u11-14

 REV64 (vector, 8H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/REV64_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/REV64_v_8H.html)     1        -     -     1     u11-14

 REV64 (vector, 2S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/REV64_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/REV64_v_2S.html)     1        -     -     1     u11-14

 REV64 (vector, 4S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/REV64_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/REV64_v_4S.html)     1        -     -     1     u11-14

RSHRN                                     3          0.25     1        -     -     1     u11-14

 RSHRN (8H)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/RSHRN_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/RSHRN_8H.html)     1        -     -     1     u11-14

 RSHRN (4S)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/RSHRN_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/RSHRN_4S.html)     1        -     -     1     u11-14

 RSHRN (2D)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/RSHRN_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/RSHRN_2D.html)     1        -     -     1     u11-14

RSHRN2                                    3          0.25     1        -     -     1     u11-14

 RSHRN2 (8H)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/RSHRN2_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/RSHRN2_8H.html)     1        -     -     1     u11-14

 RSHRN2 (4S)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/RSHRN2_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/RSHRN2_4S.html)     1        -     -     1     u11-14

 RSHRN2 (2D)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/RSHRN2_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/RSHRN2_2D.html)     1        -     -     1     u11-14

RSUBHN                                    3          0.25     1        -     -     1     u11-14

 RSUBHN (8H)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/RSUBHN_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/RSUBHN_8H.html)     1        -     -     1     u11-14

 RSUBHN (4S)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/RSUBHN_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/RSUBHN_4S.html)     1        -     -     1     u11-14

 RSUBHN (2D)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/RSUBHN_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/RSUBHN_2D.html)     1        -     -     1     u11-14

RSUBHN2                                   3          0.25     1        -     -     1     u11-14

 RSUBHN2 (8H)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/RSUBHN2_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/RSUBHN2_8H.html)     1        -     -     1     u11-14

 RSUBHN2 (4S)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/RSUBHN2_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/RSUBHN2_4S.html)     1        -     -     1     u11-14

 RSUBHN2 (2D)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/RSUBHN2_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/RSUBHN2_2D.html)     1        -     -     1     u11-14

SABA                                      3          0.25     1        -     -     1     u11-14

 SABA (vector, 8B)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SABA_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SABA_v_8B.html)     1        -     -     1     u11-14

 SABA (vector, 16B)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SABA_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SABA_v_16B.html)     1        -     -     1     u11-14

 SABA (vector, 4H)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SABA_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SABA_v_4H.html)     1        -     -     1     u11-14

 SABA (vector, 8H)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SABA_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SABA_v_8H.html)     1        -     -     1     u11-14

 SABA (vector, 2S)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SABA_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SABA_v_2S.html)     1        -     -     1     u11-14

 SABA (vector, 4S)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SABA_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SABA_v_4S.html)     1        -     -     1     u11-14

SABAL                                     3          0.25     1        -     -     1     u11-14

 SABAL (vector, 8H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SABAL_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SABAL_v_8H.html)     1        -     -     1     u11-14

 SABAL (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SABAL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SABAL_v_4S.html)     1        -     -     1     u11-14

 SABAL (vector, 2D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SABAL_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SABAL_v_2D.html)     1        -     -     1     u11-14

SABAL2                                    3          0.25     1        -     -     1     u11-14

 SABAL2 (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SABAL2_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SABAL2_v_8H.html)     1        -     -     1     u11-14

 SABAL2 (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SABAL2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SABAL2_v_4S.html)     1        -     -     1     u11-14

 SABAL2 (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SABAL2_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SABAL2_v_2D.html)     1        -     -     1     u11-14

SABD                                      3          0.25     1        -     -     1     u11-14

 SABD (vector, 8B)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SABD_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SABD_v_8B.html)     1        -     -     1     u11-14

 SABD (vector, 16B)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SABD_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SABD_v_16B.html)     1        -     -     1     u11-14

 SABD (vector, 4H)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SABD_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SABD_v_4H.html)     1        -     -     1     u11-14

 SABD (vector, 8H)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SABD_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SABD_v_8H.html)     1        -     -     1     u11-14

 SABD (vector, 2S)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SABD_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SABD_v_2S.html)     1        -     -     1     u11-14

 SABD (vector, 4S)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SABD_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SABD_v_4S.html)     1        -     -     1     u11-14

SABDL                                     3          0.25     1        -     -     1     u11-14

 SABDL (vector, 8H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SABDL_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SABDL_v_8H.html)     1        -     -     1     u11-14

 SABDL (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SABDL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SABDL_v_4S.html)     1        -     -     1     u11-14

 SABDL (vector, 2D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SABDL_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SABDL_v_2D.html)     1        -     -     1     u11-14

SABDL2                                    3          0.25     1        -     -     1     u11-14

 SABDL2 (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SABDL2_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SABDL2_v_8H.html)     1        -     -     1     u11-14

 SABDL2 (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SABDL2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SABDL2_v_4S.html)     1        -     -     1     u11-14

 SABDL2 (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SABDL2_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SABDL2_v_2D.html)     1        -     -     1     u11-14

SADALP                                    3          0.25     1        -     -     1     u11-14

 SADALP (vector, 4H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SADALP_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SADALP_v_4H.html)     1        -     -     1     u11-14

 SADALP (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SADALP_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SADALP_v_8H.html)     1        -     -     1     u11-14

 SADALP (vector, 2S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SADALP_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SADALP_v_2S.html)     1        -     -     1     u11-14

 SADALP (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SADALP_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SADALP_v_4S.html)     1        -     -     1     u11-14

 SADALP (vector, 1D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SADALP_v_1D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SADALP_v_1D.html)     1        -     -     1     u11-14

 SADALP (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SADALP_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SADALP_v_2D.html)     1        -     -     1     u11-14

SADDL                                     2          0.25     1        -     -     1     u11-14

 SADDL (vector, 8H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SADDL_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SADDL_v_8H.html)     1        -     -     1     u11-14

 SADDL (vector, 4S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SADDL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SADDL_v_4S.html)     1        -     -     1     u11-14

 SADDL (vector, 2D)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SADDL_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SADDL_v_2D.html)     1        -     -     1     u11-14

SADDL2                                    2          0.25     1        -     -     1     u11-14

 SADDL2 (vector, 8H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SADDL2_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SADDL2_v_8H.html)     1        -     -     1     u11-14

 SADDL2 (vector, 4S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SADDL2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SADDL2_v_4S.html)     1        -     -     1     u11-14

 SADDL2 (vector, 2D)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SADDL2_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SADDL2_v_2D.html)     1        -     -     1     u11-14

SADDLP                                    2          0.25     1        -     -     1     u11-14

 SADDLP (vector, 4H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SADDLP_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SADDLP_v_4H.html)     1        -     -     1     u11-14

 SADDLP (vector, 8H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SADDLP_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SADDLP_v_8H.html)     1        -     -     1     u11-14

 SADDLP (vector, 2S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SADDLP_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SADDLP_v_2S.html)     1        -     -     1     u11-14

 SADDLP (vector, 4S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SADDLP_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SADDLP_v_4S.html)     1        -     -     1     u11-14

 SADDLP (vector, 1D)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SADDLP_v_1D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SADDLP_v_1D.html)     1        -     -     1     u11-14

 SADDLP (vector, 2D)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SADDLP_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SADDLP_v_2D.html)     1        -     -     1     u11-14

SADDLV                                    3          0.25     1        -     -     1     u11-14

 SADDLV (vector, 8B)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SADDLV_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SADDLV_v_8B.html)     1        -     -     1     u11-14

 SADDLV (vector, 16B)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/SADDLV_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SADDLV_v_16B.html)     1        -     -     1     u11-14

 SADDLV (vector, 4H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SADDLV_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SADDLV_v_4H.html)     1        -     -     1     u11-14

 SADDLV (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SADDLV_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SADDLV_v_8H.html)     1        -     -     1     u11-14

 SADDLV (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SADDLV_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SADDLV_v_4S.html)     1        -     -     1     u11-14

SADDW                                     2          0.25     1        -     -     1     u11-14

 SADDW (vector, 8H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SADDW_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SADDW_v_8H.html)     1        -     -     1     u11-14

 SADDW (vector, 4S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SADDW_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SADDW_v_4S.html)     1        -     -     1     u11-14

 SADDW (vector, 2D)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SADDW_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SADDW_v_2D.html)     1        -     -     1     u11-14

SADDW2                                    2          0.25     1        -     -     1     u11-14

 SADDW2 (vector, 8H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SADDW2_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SADDW2_v_8H.html)     1        -     -     1     u11-14

 SADDW2 (vector, 4S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SADDW2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SADDW2_v_4S.html)     1        -     -     1     u11-14

 SADDW2 (vector, 2D)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SADDW2_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SADDW2_v_2D.html)     1        -     -     1     u11-14

SCVTF (from gpr)                          ≤13        0.333    2        -     1     1     u8-10, u11-14?

 SCVTF (scalar, fixed-point, H from W)    [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_fp_H_from_W.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_fp_H_from_W.html)    2        -     1     1     u8-10, u11-14?

 SCVTF (scalar, fixed-point, S from W)    [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_fp_S_from_W.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_fp_S_from_W.html)    2        -     1     1     u8-10, u11-14?

 SCVTF (scalar, fixed-point, D from W)    [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_fp_D_from_W.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_fp_D_from_W.html)    2        -     1     1     u8-10, u11-14?

 SCVTF (scalar, fixed-point, H from X)    [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_fp_H_from_X.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_fp_H_from_X.html)    2        -     1     1     u8-10, u11-14?

 SCVTF (scalar, fixed-point, S from X)    [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_fp_S_from_X.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_fp_S_from_X.html)    2        -     1     1     u8-10, u11-14?

 SCVTF (scalar, fixed-point, D from X)    [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_fp_D_from_X.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_fp_D_from_X.html)    2        -     1     1     u8-10, u11-14?

 SCVTF (scalar, integer, H from W)        [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_int_H_from_W.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_int_H_from_W.html)    2        -     1     1     u8-10, u11-14?

 SCVTF (scalar, integer, S from W)        [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_int_S_from_W.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_int_S_from_W.html)    2        -     1     1     u8-10, u11-14?

 SCVTF (scalar, integer, D from W)        [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_int_D_from_W.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_int_D_from_W.html)    2        -     1     1     u8-10, u11-14?

 SCVTF (scalar, integer, H from X)        [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_int_H_from_X.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_int_H_from_X.html)    2        -     1     1     u8-10, u11-14?

 SCVTF (scalar, integer, S from X)        [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_int_S_from_X.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_int_S_from_X.html)    2        -     1     1     u8-10, u11-14?

 SCVTF (scalar, integer, D from X)        [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_int_D_from_X.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_int_D_from_X.html)    2        -     1     1     u8-10, u11-14?

SCVTF                                     3          0.25     1        -     -     1     u11-14

 SCVTF (scalar, fixed-point, H from H)    [3](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_fp_H_from_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_fp_H_from_H.html)     1        -     -     1     u11-14

 SCVTF (scalar, fixed-point, S from S)    [3](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_fp_S_from_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_fp_S_from_S.html)     1        -     -     1     u11-14

 SCVTF (scalar, fixed-point, D from D)    [3](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_fp_D_from_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_fp_D_from_D.html)     1        -     -     1     u11-14

 SCVTF (vector, fixed-point, 4H from 4H)  [3](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_v_fp_4H_from_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_v_fp_4H_from_4H.html)     1        -     -     1     u11-14

 SCVTF (vector, fixed-point, 8H from 8H)  [3](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_v_fp_8H_from_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_v_fp_8H_from_8H.html)     1        -     -     1     u11-14

 SCVTF (vector, fixed-point, 2S from 2S)  [3](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_v_fp_2S_from_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_v_fp_2S_from_2S.html)     1        -     -     1     u11-14

 SCVTF (vector, fixed-point, 4S from 4S)  [3](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_v_fp_4S_from_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_v_fp_4S_from_4S.html)     1        -     -     1     u11-14

 SCVTF (vector, fixed-point, 2D from 2D)  [3](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_v_fp_2D_from_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_v_fp_2D_from_2D.html)     1        -     -     1     u11-14

 SCVTF (scalar, integer, H from H)        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_int_H_from_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_int_H_from_H.html)     1        -     -     1     u11-14

 SCVTF (scalar, integer, S from S)        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_int_S_from_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_int_S_from_S.html)     1        -     -     1     u11-14

 SCVTF (scalar, integer, D from D)        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_int_D_from_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_s_int_D_from_D.html)     1        -     -     1     u11-14

 SCVTF (vector, integer, 4H from 4H)      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_v_int_4H_from_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_v_int_4H_from_4H.html)     1        -     -     1     u11-14

 SCVTF (vector, integer, 8H from 8H)      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_v_int_8H_from_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_v_int_8H_from_8H.html)     1        -     -     1     u11-14

 SCVTF (vector, integer, 2S from 2S)      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_v_int_2S_from_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_v_int_2S_from_2S.html)     1        -     -     1     u11-14

 SCVTF (vector, integer, 4S from 4S)      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_v_int_4S_from_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_v_int_4S_from_4S.html)     1        -     -     1     u11-14

 SCVTF (vector, integer, 2D from 2D)      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_v_int_2D_from_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SCVTF_v_int_2D_from_2D.html)     1        -     -     1     u11-14

SDOT                                      3          0.25     1        -     -     1     u11-14

 SDOT (by element, 8B)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/SDOT_by_el_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SDOT_by_el_8B.html)     1        -     -     1     u11-14

 SDOT (by element, 16B)                   [3](https://dougallj.github.io/applecpu/measurements/firestorm/SDOT_by_el_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SDOT_by_el_16B.html)     1        -     -     1     u11-14

 SDOT (vector, 8B)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SDOT_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SDOT_v_8B.html)     1        -     -     1     u11-14

 SDOT (vector, 16B)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SDOT_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SDOT_v_16B.html)     1        -     -     1     u11-14

SHA1C                                     [\[4;5\]](https://dougallj.github.io/applecpu/measurements/firestorm/SHA1C.html)      [4](https://dougallj.github.io/applecpu/measurements/firestorm/SHA1C.html)        1        -     -     1     u14

SHA1H                                     [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHA1H.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/SHA1H.html)        1        -     -     1     u14

SHA1M                                     [\[4;5\]](https://dougallj.github.io/applecpu/measurements/firestorm/SHA1M.html)      [4](https://dougallj.github.io/applecpu/measurements/firestorm/SHA1M.html)        1        -     -     1     u14

SHA1P                                     [\[4;5\]](https://dougallj.github.io/applecpu/measurements/firestorm/SHA1P.html)      [4](https://dougallj.github.io/applecpu/measurements/firestorm/SHA1P.html)        1        -     -     1     u14

SHA1SU0                                   [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHA1SU0.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/SHA1SU0.html)        1        -     -     1     u14

SHA1SU1                                   [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHA1SU1.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/SHA1SU1.html)        1        -     -     1     u14

SHA256H                                   [\[4;5\]](https://dougallj.github.io/applecpu/measurements/firestorm/SHA256H.html)      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHA256H.html)        1        -     -     1     u14

SHA256H2                                  [\[4;5\]](https://dougallj.github.io/applecpu/measurements/firestorm/SHA256H2.html)      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHA256H2.html)        1        -     -     1     u14

SHA256SU0                                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHA256SU0.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/SHA256SU0.html)        1        -     -     1     u14

SHA256SU1                                 [3](https://dougallj.github.io/applecpu/measurements/firestorm/SHA256SU1.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/SHA256SU1.html)        1        -     -     1     u14

SHA512H                                   [\[2;3\]](https://dougallj.github.io/applecpu/measurements/firestorm/SHA512H.html)      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHA512H.html)        1        -     -     1     u14

SHA512H2                                  [\[2;3\]](https://dougallj.github.io/applecpu/measurements/firestorm/SHA512H2.html)      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHA512H2.html)        1        -     -     1     u14

SHA512SU0                                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHA512SU0.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/SHA512SU0.html)        1        -     -     1     u14

SHA512SU1                                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHA512SU1.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/SHA512SU1.html)        1        -     -     1     u14

SHADD                                     2          0.25     1        -     -     1     u11-14

 SHADD (vector, 8B)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHADD_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHADD_v_8B.html)     1        -     -     1     u11-14

 SHADD (vector, 16B)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHADD_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHADD_v_16B.html)     1        -     -     1     u11-14

 SHADD (vector, 4H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHADD_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHADD_v_4H.html)     1        -     -     1     u11-14

 SHADD (vector, 8H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHADD_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHADD_v_8H.html)     1        -     -     1     u11-14

 SHADD (vector, 2S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHADD_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHADD_v_2S.html)     1        -     -     1     u11-14

 SHADD (vector, 4S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHADD_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHADD_v_4S.html)     1        -     -     1     u11-14

SHL                                       2          0.25     1        -     -     1     u11-14

 SHL (vector, 8B)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHL_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHL_v_8B.html)     1        -     -     1     u11-14

 SHL (vector, 16B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHL_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHL_v_16B.html)     1        -     -     1     u11-14

 SHL (vector, 4H)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHL_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHL_v_4H.html)     1        -     -     1     u11-14

 SHL (vector, 8H)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHL_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHL_v_8H.html)     1        -     -     1     u11-14

 SHL (vector, 2S)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHL_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHL_v_2S.html)     1        -     -     1     u11-14

 SHL (vector, 4S)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHL_v_4S.html)     1        -     -     1     u11-14

 SHL (vector, 2D)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHL_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHL_v_2D.html)     1        -     -     1     u11-14

 SHL (scalar, D)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHL_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHL_s_D.html)     1        -     -     1     u11-14

SHLL                                      2          0.25     1        -     -     1     u11-14

 SHLL (vector, 8H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHLL_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHLL_v_8H.html)     1        -     -     1     u11-14

 SHLL (vector, 4S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHLL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHLL_v_4S.html)     1        -     -     1     u11-14

 SHLL (vector, 2D)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHLL_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHLL_v_2D.html)     1        -     -     1     u11-14

SHLL2                                     2          0.25     1        -     -     1     u11-14

 SHLL2 (vector, 8H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHLL2_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHLL2_v_8H.html)     1        -     -     1     u11-14

 SHLL2 (vector, 4S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHLL2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHLL2_v_4S.html)     1        -     -     1     u11-14

 SHLL2 (vector, 2D)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHLL2_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHLL2_v_2D.html)     1        -     -     1     u11-14

SHRN                                      3          0.25     1        -     -     1     u11-14

 SHRN (8H)                                [3](https://dougallj.github.io/applecpu/measurements/firestorm/SHRN_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHRN_8H.html)     1        -     -     1     u11-14

 SHRN (4S)                                [3](https://dougallj.github.io/applecpu/measurements/firestorm/SHRN_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHRN_4S.html)     1        -     -     1     u11-14

 SHRN (2D)                                [3](https://dougallj.github.io/applecpu/measurements/firestorm/SHRN_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHRN_2D.html)     1        -     -     1     u11-14

SHRN2                                     3          0.25     1        -     -     1     u11-14

 SHRN2 (8H)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/SHRN2_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHRN2_8H.html)     1        -     -     1     u11-14

 SHRN2 (4S)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/SHRN2_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHRN2_4S.html)     1        -     -     1     u11-14

 SHRN2 (2D)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/SHRN2_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHRN2_2D.html)     1        -     -     1     u11-14

SHSUB                                     2          0.25     1        -     -     1     u11-14

 SHSUB (vector, 8B)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHSUB_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHSUB_v_8B.html)     1        -     -     1     u11-14

 SHSUB (vector, 16B)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHSUB_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHSUB_v_16B.html)     1        -     -     1     u11-14

 SHSUB (vector, 4H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHSUB_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHSUB_v_4H.html)     1        -     -     1     u11-14

 SHSUB (vector, 8H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHSUB_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHSUB_v_8H.html)     1        -     -     1     u11-14

 SHSUB (vector, 2S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHSUB_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHSUB_v_2S.html)     1        -     -     1     u11-14

 SHSUB (vector, 4S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SHSUB_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SHSUB_v_4S.html)     1        -     -     1     u11-14

SLI                                       2          0.25     1        -     -     1     u11-14

 SLI (vector, 8B)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/SLI_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SLI_v_8B.html)     1        -     -     1     u11-14

 SLI (vector, 16B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SLI_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SLI_v_16B.html)     1        -     -     1     u11-14

 SLI (vector, 4H)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/SLI_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SLI_v_4H.html)     1        -     -     1     u11-14

 SLI (vector, 8H)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/SLI_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SLI_v_8H.html)     1        -     -     1     u11-14

 SLI (vector, 2S)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/SLI_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SLI_v_2S.html)     1        -     -     1     u11-14

 SLI (vector, 4S)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/SLI_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SLI_v_4S.html)     1        -     -     1     u11-14

 SLI (vector, 2D)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/SLI_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SLI_v_2D.html)     1        -     -     1     u11-14

 SLI (scalar, D)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/SLI_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SLI_s_D.html)     1        -     -     1     u11-14

SMAX                                      2          0.25     1        -     -     1     u11-14

 SMAX (vector, 8B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SMAX_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMAX_v_8B.html)     1        -     -     1     u11-14

 SMAX (vector, 16B)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SMAX_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMAX_v_16B.html)     1        -     -     1     u11-14

 SMAX (vector, 4H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SMAX_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMAX_v_4H.html)     1        -     -     1     u11-14

 SMAX (vector, 8H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SMAX_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMAX_v_8H.html)     1        -     -     1     u11-14

 SMAX (vector, 2S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SMAX_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMAX_v_2S.html)     1        -     -     1     u11-14

 SMAX (vector, 4S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SMAX_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMAX_v_4S.html)     1        -     -     1     u11-14

SMAXP                                     2          0.25     1        -     -     1     u11-14

 SMAXP (vector, 8B)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SMAXP_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMAXP_v_8B.html)     1        -     -     1     u11-14

 SMAXP (vector, 16B)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SMAXP_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMAXP_v_16B.html)     1        -     -     1     u11-14

 SMAXP (vector, 4H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SMAXP_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMAXP_v_4H.html)     1        -     -     1     u11-14

 SMAXP (vector, 8H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SMAXP_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMAXP_v_8H.html)     1        -     -     1     u11-14

 SMAXP (vector, 2S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SMAXP_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMAXP_v_2S.html)     1        -     -     1     u11-14

 SMAXP (vector, 4S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SMAXP_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMAXP_v_4S.html)     1        -     -     1     u11-14

SMAXV                                     3          0.25     1        -     -     1     u11-14

 SMAXV (vector, 8B)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMAXV_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMAXV_v_8B.html)     1        -     -     1     u11-14

 SMAXV (vector, 16B)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMAXV_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMAXV_v_16B.html)     1        -     -     1     u11-14

 SMAXV (vector, 4H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMAXV_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMAXV_v_4H.html)     1        -     -     1     u11-14

 SMAXV (vector, 8H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMAXV_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMAXV_v_8H.html)     1        -     -     1     u11-14

 SMAXV (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMAXV_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMAXV_v_4S.html)     1        -     -     1     u11-14

SMIN                                      2          0.25     1        -     -     1     u11-14

 SMIN (vector, 8B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SMIN_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMIN_v_8B.html)     1        -     -     1     u11-14

 SMIN (vector, 16B)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SMIN_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMIN_v_16B.html)     1        -     -     1     u11-14

 SMIN (vector, 4H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SMIN_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMIN_v_4H.html)     1        -     -     1     u11-14

 SMIN (vector, 8H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SMIN_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMIN_v_8H.html)     1        -     -     1     u11-14

 SMIN (vector, 2S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SMIN_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMIN_v_2S.html)     1        -     -     1     u11-14

 SMIN (vector, 4S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SMIN_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMIN_v_4S.html)     1        -     -     1     u11-14

SMINP                                     2          0.25     1        -     -     1     u11-14

 SMINP (vector, 8B)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SMINP_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMINP_v_8B.html)     1        -     -     1     u11-14

 SMINP (vector, 16B)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SMINP_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMINP_v_16B.html)     1        -     -     1     u11-14

 SMINP (vector, 4H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SMINP_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMINP_v_4H.html)     1        -     -     1     u11-14

 SMINP (vector, 8H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SMINP_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMINP_v_8H.html)     1        -     -     1     u11-14

 SMINP (vector, 2S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SMINP_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMINP_v_2S.html)     1        -     -     1     u11-14

 SMINP (vector, 4S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SMINP_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMINP_v_4S.html)     1        -     -     1     u11-14

SMINV                                     3          0.25     1        -     -     1     u11-14

 SMINV (vector, 8B)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMINV_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMINV_v_8B.html)     1        -     -     1     u11-14

 SMINV (vector, 16B)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMINV_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMINV_v_16B.html)     1        -     -     1     u11-14

 SMINV (vector, 4H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMINV_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMINV_v_4H.html)     1        -     -     1     u11-14

 SMINV (vector, 8H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMINV_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMINV_v_8H.html)     1        -     -     1     u11-14

 SMINV (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMINV_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMINV_v_4S.html)     1        -     -     1     u11-14

SMLAL                                     3          0.25     1        -     -     1     u11-14

 SMLAL (by element, 4S)                   [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMLAL_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMLAL_by_el_4S.html)     1        -     -     1     u11-14

 SMLAL (by element, 2D)                   [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMLAL_by_el_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMLAL_by_el_2D.html)     1        -     -     1     u11-14

SMLAL2                                    3          0.25     1        -     -     1     u11-14

 SMLAL2 (by element, 4S)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMLAL2_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMLAL2_by_el_4S.html)     1        -     -     1     u11-14

 SMLAL2 (by element, 2D)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMLAL2_by_el_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMLAL2_by_el_2D.html)     1        -     -     1     u11-14

SMLAL                                     3          0.25     1        -     -     1     u11-14

 SMLAL (vector, 8H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMLAL_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMLAL_v_8H.html)     1        -     -     1     u11-14

 SMLAL (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMLAL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMLAL_v_4S.html)     1        -     -     1     u11-14

 SMLAL (vector, 2D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMLAL_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMLAL_v_2D.html)     1        -     -     1     u11-14

SMLAL2                                    3          0.25     1        -     -     1     u11-14

 SMLAL2 (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMLAL2_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMLAL2_v_8H.html)     1        -     -     1     u11-14

 SMLAL2 (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMLAL2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMLAL2_v_4S.html)     1        -     -     1     u11-14

 SMLAL2 (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMLAL2_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMLAL2_v_2D.html)     1        -     -     1     u11-14

SMLSL                                     3          0.25     1        -     -     1     u11-14

 SMLSL (by element, 4S)                   [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMLSL_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMLSL_by_el_4S.html)     1        -     -     1     u11-14

 SMLSL (by element, 2D)                   [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMLSL_by_el_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMLSL_by_el_2D.html)     1        -     -     1     u11-14

SMLSL2                                    3          0.25     1        -     -     1     u11-14

 SMLSL2 (by element, 4S)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMLSL2_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMLSL2_by_el_4S.html)     1        -     -     1     u11-14

 SMLSL2 (by element, 2D)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMLSL2_by_el_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMLSL2_by_el_2D.html)     1        -     -     1     u11-14

SMLSL                                     3          0.25     1        -     -     1     u11-14

 SMLSL (vector, 8H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMLSL_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMLSL_v_8H.html)     1        -     -     1     u11-14

 SMLSL (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMLSL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMLSL_v_4S.html)     1        -     -     1     u11-14

 SMLSL (vector, 2D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMLSL_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMLSL_v_2D.html)     1        -     -     1     u11-14

SMLSL2                                    3          0.25     1        -     -     1     u11-14

 SMLSL2 (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMLSL2_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMLSL2_v_8H.html)     1        -     -     1     u11-14

 SMLSL2 (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMLSL2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMLSL2_v_4S.html)     1        -     -     1     u11-14

 SMLSL2 (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMLSL2_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMLSL2_v_2D.html)     1        -     -     1     u11-14

SMOV                                      ≤10        0.5      1        1     -     1

 SMOV (B to W)                            [≤10](https://dougallj.github.io/applecpu/measurements/firestorm/SMOV_B_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/SMOV_B_to_W.html)      1        1     -     1

 SMOV (H to W)                            [≤10](https://dougallj.github.io/applecpu/measurements/firestorm/SMOV_H_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/SMOV_H_to_W.html)      1        1     -     1

 SMOV (B to X)                            [≤10](https://dougallj.github.io/applecpu/measurements/firestorm/SMOV_B_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/SMOV_B_to_X.html)      1        1     -     1

 SMOV (H to X)                            [≤10](https://dougallj.github.io/applecpu/measurements/firestorm/SMOV_H_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/SMOV_H_to_X.html)      1        1     -     1

 SMOV (S to X)                            [≤10](https://dougallj.github.io/applecpu/measurements/firestorm/SMOV_S_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/SMOV_S_to_X.html)      1        1     -     1

SMULL                                     3          0.25     1        -     -     1     u11-14

 SMULL (by element, 4S)                   [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMULL_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMULL_by_el_4S.html)     1        -     -     1     u11-14

 SMULL (by element, 2D)                   [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMULL_by_el_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMULL_by_el_2D.html)     1        -     -     1     u11-14

SMULL2                                    3          0.25     1        -     -     1     u11-14

 SMULL2 (by element, 4S)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMULL2_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMULL2_by_el_4S.html)     1        -     -     1     u11-14

 SMULL2 (by element, 2D)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMULL2_by_el_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMULL2_by_el_2D.html)     1        -     -     1     u11-14

SMULL                                     3          0.25     1        -     -     1     u11-14

 SMULL (vector, 8H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMULL_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMULL_v_8H.html)     1        -     -     1     u11-14

 SMULL (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMULL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMULL_v_4S.html)     1        -     -     1     u11-14

 SMULL (vector, 2D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMULL_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMULL_v_2D.html)     1        -     -     1     u11-14

SMULL2                                    3          0.25     1        -     -     1     u11-14

 SMULL2 (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMULL2_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMULL2_v_8H.html)     1        -     -     1     u11-14

 SMULL2 (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMULL2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMULL2_v_4S.html)     1        -     -     1     u11-14

 SMULL2 (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SMULL2_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SMULL2_v_2D.html)     1        -     -     1     u11-14

SQABS                                     3          0.25     1        -     -     1     u11-14

 SQABS (scalar, B)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQABS_s_B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQABS_s_B.html)     1        -     -     1     u11-14

 SQABS (scalar, H)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQABS_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQABS_s_H.html)     1        -     -     1     u11-14

 SQABS (scalar, S)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQABS_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQABS_s_S.html)     1        -     -     1     u11-14

 SQABS (scalar, D)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQABS_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQABS_s_D.html)     1        -     -     1     u11-14

 SQABS (vector, 8B)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQABS_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQABS_v_8B.html)     1        -     -     1     u11-14

 SQABS (vector, 16B)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQABS_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQABS_v_16B.html)     1        -     -     1     u11-14

 SQABS (vector, 4H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQABS_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQABS_v_4H.html)     1        -     -     1     u11-14

 SQABS (vector, 8H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQABS_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQABS_v_8H.html)     1        -     -     1     u11-14

 SQABS (vector, 2S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQABS_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQABS_v_2S.html)     1        -     -     1     u11-14

 SQABS (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQABS_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQABS_v_4S.html)     1        -     -     1     u11-14

 SQABS (vector, 2D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQABS_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQABS_v_2D.html)     1        -     -     1     u11-14

SQADD                                     3          0.25     1        -     -     1     u11-14

 SQADD (scalar, B)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQADD_s_B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQADD_s_B.html)     1        -     -     1     u11-14

 SQADD (scalar, H)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQADD_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQADD_s_H.html)     1        -     -     1     u11-14

 SQADD (scalar, S)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQADD_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQADD_s_S.html)     1        -     -     1     u11-14

 SQADD (scalar, D)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQADD_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQADD_s_D.html)     1        -     -     1     u11-14

 SQADD (vector, 8B)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQADD_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQADD_v_8B.html)     1        -     -     1     u11-14

 SQADD (vector, 16B)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQADD_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQADD_v_16B.html)     1        -     -     1     u11-14

 SQADD (vector, 4H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQADD_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQADD_v_4H.html)     1        -     -     1     u11-14

 SQADD (vector, 8H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQADD_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQADD_v_8H.html)     1        -     -     1     u11-14

 SQADD (vector, 2S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQADD_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQADD_v_2S.html)     1        -     -     1     u11-14

 SQADD (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQADD_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQADD_v_4S.html)     1        -     -     1     u11-14

 SQADD (vector, 2D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQADD_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQADD_v_2D.html)     1        -     -     1     u11-14

SQDMLAL                                   3          0.25     1        -     -     1     u11-14

 SQDMLAL (by element, S)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLAL_by_el_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLAL_by_el_S.html)     1        -     -     1     u11-14

 SQDMLAL (by element, D)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLAL_by_el_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLAL_by_el_D.html)     1        -     -     1     u11-14

 SQDMLAL (by element, 4S)                 [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLAL_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLAL_by_el_4S.html)     1        -     -     1     u11-14

 SQDMLAL (by element, 2D)                 [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLAL_by_el_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLAL_by_el_2D.html)     1        -     -     1     u11-14

SQDMLAL2                                  3          0.25     1        -     -     1     u11-14

 SQDMLAL2 (by element, 4S)                [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLAL2_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLAL2_by_el_4S.html)     1        -     -     1     u11-14

 SQDMLAL2 (by element, 2D)                [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLAL2_by_el_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLAL2_by_el_2D.html)     1        -     -     1     u11-14

SQDMLAL                                   3          0.25     1        -     -     1     u11-14

 SQDMLAL (scalar, S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLAL_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLAL_s_S.html)     1        -     -     1     u11-14

 SQDMLAL (scalar, D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLAL_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLAL_s_D.html)     1        -     -     1     u11-14

 SQDMLAL (vector, 4S)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLAL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLAL_v_4S.html)     1        -     -     1     u11-14

 SQDMLAL (vector, 2D)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLAL_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLAL_v_2D.html)     1        -     -     1     u11-14

SQDMLAL2                                  3          0.25     1        -     -     1     u11-14

 SQDMLAL2 (vector, 4S)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLAL2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLAL2_v_4S.html)     1        -     -     1     u11-14

 SQDMLAL2 (vector, 2D)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLAL2_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLAL2_v_2D.html)     1        -     -     1     u11-14

SQDMLSL                                   3          0.25     1        -     -     1     u11-14

 SQDMLSL (by element, S)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLSL_by_el_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLSL_by_el_S.html)     1        -     -     1     u11-14

 SQDMLSL (by element, D)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLSL_by_el_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLSL_by_el_D.html)     1        -     -     1     u11-14

 SQDMLSL (by element, 4S)                 [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLSL_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLSL_by_el_4S.html)     1        -     -     1     u11-14

 SQDMLSL (by element, 2D)                 [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLSL_by_el_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLSL_by_el_2D.html)     1        -     -     1     u11-14

SQDMLSL2                                  3          0.25     1        -     -     1     u11-14

 SQDMLSL2 (by element, 4S)                [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLSL2_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLSL2_by_el_4S.html)     1        -     -     1     u11-14

 SQDMLSL2 (by element, 2D)                [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLSL2_by_el_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLSL2_by_el_2D.html)     1        -     -     1     u11-14

SQDMLSL                                   3          0.25     1        -     -     1     u11-14

 SQDMLSL (scalar, S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLSL_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLSL_s_S.html)     1        -     -     1     u11-14

 SQDMLSL (scalar, D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLSL_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLSL_s_D.html)     1        -     -     1     u11-14

 SQDMLSL (vector, 4S)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLSL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLSL_v_4S.html)     1        -     -     1     u11-14

 SQDMLSL (vector, 2D)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLSL_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLSL_v_2D.html)     1        -     -     1     u11-14

SQDMLSL2                                  3          0.25     1        -     -     1     u11-14

 SQDMLSL2 (vector, 4S)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLSL2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLSL2_v_4S.html)     1        -     -     1     u11-14

 SQDMLSL2 (vector, 2D)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLSL2_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMLSL2_v_2D.html)     1        -     -     1     u11-14

SQDMULH                                   3          0.25     1        -     -     1     u11-14

 SQDMULH (by element, H)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULH_by_el_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULH_by_el_H.html)     1        -     -     1     u11-14

 SQDMULH (by element, S)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULH_by_el_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULH_by_el_S.html)     1        -     -     1     u11-14

 SQDMULH (by element, 4H)                 [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULH_by_el_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULH_by_el_4H.html)     1        -     -     1     u11-14

 SQDMULH (by element, 8H)                 [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULH_by_el_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULH_by_el_8H.html)     1        -     -     1     u11-14

 SQDMULH (by element, 2S)                 [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULH_by_el_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULH_by_el_2S.html)     1        -     -     1     u11-14

 SQDMULH (by element, 4S)                 [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULH_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULH_by_el_4S.html)     1        -     -     1     u11-14

 SQDMULH (scalar, H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULH_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULH_s_H.html)     1        -     -     1     u11-14

 SQDMULH (scalar, S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULH_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULH_s_S.html)     1        -     -     1     u11-14

 SQDMULH (vector, 4H)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULH_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULH_v_4H.html)     1        -     -     1     u11-14

 SQDMULH (vector, 8H)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULH_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULH_v_8H.html)     1        -     -     1     u11-14

 SQDMULH (vector, 2S)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULH_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULH_v_2S.html)     1        -     -     1     u11-14

 SQDMULH (vector, 4S)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULH_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULH_v_4S.html)     1        -     -     1     u11-14

SQDMULL                                   3          0.25     1        -     -     1     u11-14

 SQDMULL (by element, S)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULL_by_el_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULL_by_el_S.html)     1        -     -     1     u11-14

 SQDMULL (by element, D)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULL_by_el_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULL_by_el_D.html)     1        -     -     1     u11-14

 SQDMULL (by element, 4S)                 [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULL_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULL_by_el_4S.html)     1        -     -     1     u11-14

 SQDMULL (by element, 2D)                 [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULL_by_el_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULL_by_el_2D.html)     1        -     -     1     u11-14

SQDMULL2                                  3          0.25     1        -     -     1     u11-14

 SQDMULL2 (by element, 4S)                [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULL2_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULL2_by_el_4S.html)     1        -     -     1     u11-14

 SQDMULL2 (by element, 2D)                [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULL2_by_el_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULL2_by_el_2D.html)     1        -     -     1     u11-14

SQDMULL                                   3          0.25     1        -     -     1     u11-14

 SQDMULL (scalar, S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULL_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULL_s_S.html)     1        -     -     1     u11-14

 SQDMULL (scalar, D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULL_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULL_s_D.html)     1        -     -     1     u11-14

 SQDMULL (vector, 4S)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULL_v_4S.html)     1        -     -     1     u11-14

 SQDMULL (vector, 2D)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULL_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULL_v_2D.html)     1        -     -     1     u11-14

SQDMULL2                                  3          0.25     1        -     -     1     u11-14

 SQDMULL2 (vector, 4S)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULL2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULL2_v_4S.html)     1        -     -     1     u11-14

 SQDMULL2 (vector, 2D)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULL2_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQDMULL2_v_2D.html)     1        -     -     1     u11-14

SQNEG                                     3          0.25     1        -     -     1     u11-14

 SQNEG (scalar, B)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQNEG_s_B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQNEG_s_B.html)     1        -     -     1     u11-14

 SQNEG (scalar, H)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQNEG_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQNEG_s_H.html)     1        -     -     1     u11-14

 SQNEG (scalar, S)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQNEG_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQNEG_s_S.html)     1        -     -     1     u11-14

 SQNEG (scalar, D)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQNEG_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQNEG_s_D.html)     1        -     -     1     u11-14

 SQNEG (vector, 8B)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQNEG_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQNEG_v_8B.html)     1        -     -     1     u11-14

 SQNEG (vector, 16B)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQNEG_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQNEG_v_16B.html)     1        -     -     1     u11-14

 SQNEG (vector, 4H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQNEG_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQNEG_v_4H.html)     1        -     -     1     u11-14

 SQNEG (vector, 8H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQNEG_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQNEG_v_8H.html)     1        -     -     1     u11-14

 SQNEG (vector, 2S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQNEG_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQNEG_v_2S.html)     1        -     -     1     u11-14

 SQNEG (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQNEG_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQNEG_v_4S.html)     1        -     -     1     u11-14

 SQNEG (vector, 2D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQNEG_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQNEG_v_2D.html)     1        -     -     1     u11-14

SQRDMLAH                                  3          0.25     1        -     -     1     u11-14

 SQRDMLAH (by element, H)                 [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLAH_by_el_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLAH_by_el_H.html)     1        -     -     1     u11-14

 SQRDMLAH (by element, S)                 [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLAH_by_el_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLAH_by_el_S.html)     1        -     -     1     u11-14

 SQRDMLAH (by element, 4H)                [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLAH_by_el_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLAH_by_el_4H.html)     1        -     -     1     u11-14

 SQRDMLAH (by element, 8H)                [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLAH_by_el_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLAH_by_el_8H.html)     1        -     -     1     u11-14

 SQRDMLAH (by element, 2S)                [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLAH_by_el_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLAH_by_el_2S.html)     1        -     -     1     u11-14

 SQRDMLAH (by element, 4S)                [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLAH_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLAH_by_el_4S.html)     1        -     -     1     u11-14

 SQRDMLAH (scalar, H)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLAH_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLAH_s_H.html)     1        -     -     1     u11-14

 SQRDMLAH (scalar, S)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLAH_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLAH_s_S.html)     1        -     -     1     u11-14

 SQRDMLAH (vector, 4H)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLAH_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLAH_v_4H.html)     1        -     -     1     u11-14

 SQRDMLAH (vector, 8H)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLAH_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLAH_v_8H.html)     1        -     -     1     u11-14

 SQRDMLAH (vector, 2S)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLAH_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLAH_v_2S.html)     1        -     -     1     u11-14

 SQRDMLAH (vector, 4S)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLAH_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLAH_v_4S.html)     1        -     -     1     u11-14

SQRDMLSH                                  3          0.25     1        -     -     1     u11-14

 SQRDMLSH (by element, H)                 [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLSH_by_el_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLSH_by_el_H.html)     1        -     -     1     u11-14

 SQRDMLSH (by element, S)                 [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLSH_by_el_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLSH_by_el_S.html)     1        -     -     1     u11-14

 SQRDMLSH (by element, 4H)                [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLSH_by_el_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLSH_by_el_4H.html)     1        -     -     1     u11-14

 SQRDMLSH (by element, 8H)                [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLSH_by_el_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLSH_by_el_8H.html)     1        -     -     1     u11-14

 SQRDMLSH (by element, 2S)                [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLSH_by_el_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLSH_by_el_2S.html)     1        -     -     1     u11-14

 SQRDMLSH (by element, 4S)                [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLSH_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLSH_by_el_4S.html)     1        -     -     1     u11-14

 SQRDMLSH (scalar, H)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLSH_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLSH_s_H.html)     1        -     -     1     u11-14

 SQRDMLSH (scalar, S)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLSH_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLSH_s_S.html)     1        -     -     1     u11-14

 SQRDMLSH (vector, 4H)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLSH_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLSH_v_4H.html)     1        -     -     1     u11-14

 SQRDMLSH (vector, 8H)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLSH_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLSH_v_8H.html)     1        -     -     1     u11-14

 SQRDMLSH (vector, 2S)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLSH_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLSH_v_2S.html)     1        -     -     1     u11-14

 SQRDMLSH (vector, 4S)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLSH_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMLSH_v_4S.html)     1        -     -     1     u11-14

SQRDMULH                                  3          0.25     1        -     -     1     u11-14

 SQRDMULH (by element, H)                 [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMULH_by_el_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMULH_by_el_H.html)     1        -     -     1     u11-14

 SQRDMULH (by element, S)                 [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMULH_by_el_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMULH_by_el_S.html)     1        -     -     1     u11-14

 SQRDMULH (by element, 4H)                [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMULH_by_el_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMULH_by_el_4H.html)     1        -     -     1     u11-14

 SQRDMULH (by element, 8H)                [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMULH_by_el_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMULH_by_el_8H.html)     1        -     -     1     u11-14

 SQRDMULH (by element, 2S)                [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMULH_by_el_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMULH_by_el_2S.html)     1        -     -     1     u11-14

 SQRDMULH (by element, 4S)                [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMULH_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMULH_by_el_4S.html)     1        -     -     1     u11-14

 SQRDMULH (scalar, H)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMULH_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMULH_s_H.html)     1        -     -     1     u11-14

 SQRDMULH (scalar, S)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMULH_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMULH_s_S.html)     1        -     -     1     u11-14

 SQRDMULH (vector, 4H)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMULH_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMULH_v_4H.html)     1        -     -     1     u11-14

 SQRDMULH (vector, 8H)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMULH_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMULH_v_8H.html)     1        -     -     1     u11-14

 SQRDMULH (vector, 2S)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMULH_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMULH_v_2S.html)     1        -     -     1     u11-14

 SQRDMULH (vector, 4S)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMULH_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRDMULH_v_4S.html)     1        -     -     1     u11-14

SQRSHL                                    3          0.25     1        -     -     1     u11-14

 SQRSHL (scalar, B)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHL_s_B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHL_s_B.html)     1        -     -     1     u11-14

 SQRSHL (scalar, H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHL_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHL_s_H.html)     1        -     -     1     u11-14

 SQRSHL (scalar, S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHL_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHL_s_S.html)     1        -     -     1     u11-14

 SQRSHL (scalar, D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHL_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHL_s_D.html)     1        -     -     1     u11-14

 SQRSHL (vector, 8B)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHL_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHL_v_8B.html)     1        -     -     1     u11-14

 SQRSHL (vector, 16B)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHL_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHL_v_16B.html)     1        -     -     1     u11-14

 SQRSHL (vector, 4H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHL_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHL_v_4H.html)     1        -     -     1     u11-14

 SQRSHL (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHL_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHL_v_8H.html)     1        -     -     1     u11-14

 SQRSHL (vector, 2S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHL_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHL_v_2S.html)     1        -     -     1     u11-14

 SQRSHL (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHL_v_4S.html)     1        -     -     1     u11-14

 SQRSHL (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHL_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHL_v_2D.html)     1        -     -     1     u11-14

SQRSHRN                                   3          0.25     1        -     -     1     u11-14

 SQRSHRN (H)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRN_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRN_H.html)     1        -     -     1     u11-14

 SQRSHRN (S)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRN_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRN_S.html)     1        -     -     1     u11-14

 SQRSHRN (D)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRN_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRN_D.html)     1        -     -     1     u11-14

 SQRSHRN (8H)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRN_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRN_8H.html)     1        -     -     1     u11-14

 SQRSHRN (4S)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRN_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRN_4S.html)     1        -     -     1     u11-14

 SQRSHRN (2D)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRN_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRN_2D.html)     1        -     -     1     u11-14

SQRSHRN2                                  3          0.25     1        -     -     1     u11-14

 SQRSHRN2 (8H)                            [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRN2_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRN2_8H.html)     1        -     -     1     u11-14

 SQRSHRN2 (4S)                            [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRN2_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRN2_4S.html)     1        -     -     1     u11-14

 SQRSHRN2 (2D)                            [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRN2_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRN2_2D.html)     1        -     -     1     u11-14

SQRSHRUN                                  3          0.25     1        -     -     1     u11-14

 SQRSHRUN (H)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRUN_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRUN_H.html)     1        -     -     1     u11-14

 SQRSHRUN (S)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRUN_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRUN_S.html)     1        -     -     1     u11-14

 SQRSHRUN (D)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRUN_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRUN_D.html)     1        -     -     1     u11-14

 SQRSHRUN (8H)                            [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRUN_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRUN_8H.html)     1        -     -     1     u11-14

 SQRSHRUN (4S)                            [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRUN_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRUN_4S.html)     1        -     -     1     u11-14

 SQRSHRUN (2D)                            [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRUN_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRUN_2D.html)     1        -     -     1     u11-14

SQRSHRUN2                                 3          0.25     1        -     -     1     u11-14

 SQRSHRUN2 (8H)                           [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRUN2_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRUN2_8H.html)     1        -     -     1     u11-14

 SQRSHRUN2 (4S)                           [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRUN2_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRUN2_4S.html)     1        -     -     1     u11-14

 SQRSHRUN2 (2D)                           [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRUN2_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQRSHRUN2_2D.html)     1        -     -     1     u11-14

SQSHL                                     2          0.25     1        -     -     1     u11-14

 SQSHL (immediate, scalar, B)             [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_imm_s_B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_imm_s_B.html)     1        -     -     1     u11-14

 SQSHL (immediate, scalar, H)             [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_imm_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_imm_s_H.html)     1        -     -     1     u11-14

 SQSHL (immediate, scalar, S)             [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_imm_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_imm_s_S.html)     1        -     -     1     u11-14

 SQSHL (immediate, scalar, D)             [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_imm_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_imm_s_D.html)     1        -     -     1     u11-14

 SQSHL (immediate, vector, 8B)            [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_imm_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_imm_v_8B.html)     1        -     -     1     u11-14

 SQSHL (immediate, vector, 16B)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_imm_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_imm_v_16B.html)     1        -     -     1     u11-14

 SQSHL (immediate, vector, 4H)            [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_imm_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_imm_v_4H.html)     1        -     -     1     u11-14

 SQSHL (immediate, vector, 8H)            [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_imm_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_imm_v_8H.html)     1        -     -     1     u11-14

 SQSHL (immediate, vector, 2S)            [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_imm_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_imm_v_2S.html)     1        -     -     1     u11-14

 SQSHL (immediate, vector, 4S)            [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_imm_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_imm_v_4S.html)     1        -     -     1     u11-14

 SQSHL (immediate, vector, 2D)            [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_imm_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_imm_v_2D.html)     1        -     -     1     u11-14

 SQSHL (scalar, B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_s_B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_s_B.html)     1        -     -     1     u11-14

 SQSHL (scalar, H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_s_H.html)     1        -     -     1     u11-14

 SQSHL (scalar, S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_s_S.html)     1        -     -     1     u11-14

 SQSHL (scalar, D)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_s_D.html)     1        -     -     1     u11-14

 SQSHL (vector, 8B)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_v_8B.html)     1        -     -     1     u11-14

 SQSHL (vector, 16B)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_v_16B.html)     1        -     -     1     u11-14

 SQSHL (vector, 4H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_v_4H.html)     1        -     -     1     u11-14

 SQSHL (vector, 8H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_v_8H.html)     1        -     -     1     u11-14

 SQSHL (vector, 2S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_v_2S.html)     1        -     -     1     u11-14

 SQSHL (vector, 4S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_v_4S.html)     1        -     -     1     u11-14

 SQSHL (vector, 2D)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHL_v_2D.html)     1        -     -     1     u11-14

SQSHLU                                    2          0.25     1        -     -     1     u11-14

 SQSHLU (scalar, B)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHLU_s_B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHLU_s_B.html)     1        -     -     1     u11-14

 SQSHLU (scalar, H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHLU_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHLU_s_H.html)     1        -     -     1     u11-14

 SQSHLU (scalar, S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHLU_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHLU_s_S.html)     1        -     -     1     u11-14

 SQSHLU (scalar, D)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHLU_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHLU_s_D.html)     1        -     -     1     u11-14

 SQSHLU (vector, 8B)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHLU_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHLU_v_8B.html)     1        -     -     1     u11-14

 SQSHLU (vector, 16B)                     [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHLU_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHLU_v_16B.html)     1        -     -     1     u11-14

 SQSHLU (vector, 4H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHLU_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHLU_v_4H.html)     1        -     -     1     u11-14

 SQSHLU (vector, 8H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHLU_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHLU_v_8H.html)     1        -     -     1     u11-14

 SQSHLU (vector, 2S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHLU_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHLU_v_2S.html)     1        -     -     1     u11-14

 SQSHLU (vector, 4S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHLU_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHLU_v_4S.html)     1        -     -     1     u11-14

 SQSHLU (vector, 2D)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHLU_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHLU_v_2D.html)     1        -     -     1     u11-14

SQSHRN                                    3          0.25     1        -     -     1     u11-14

 SQSHRN (H)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRN_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRN_H.html)     1        -     -     1     u11-14

 SQSHRN (S)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRN_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRN_S.html)     1        -     -     1     u11-14

 SQSHRN (D)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRN_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRN_D.html)     1        -     -     1     u11-14

 SQSHRN (8H)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRN_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRN_8H.html)     1        -     -     1     u11-14

 SQSHRN (4S)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRN_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRN_4S.html)     1        -     -     1     u11-14

 SQSHRN (2D)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRN_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRN_2D.html)     1        -     -     1     u11-14

SQSHRN2                                   3          0.25     1        -     -     1     u11-14

 SQSHRN2 (8H)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRN2_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRN2_8H.html)     1        -     -     1     u11-14

 SQSHRN2 (4S)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRN2_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRN2_4S.html)     1        -     -     1     u11-14

 SQSHRN2 (2D)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRN2_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRN2_2D.html)     1        -     -     1     u11-14

SQSHRUN                                   3          0.25     1        -     -     1     u11-14

 SQSHRUN (H)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRUN_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRUN_H.html)     1        -     -     1     u11-14

 SQSHRUN (S)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRUN_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRUN_S.html)     1        -     -     1     u11-14

 SQSHRUN (D)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRUN_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRUN_D.html)     1        -     -     1     u11-14

 SQSHRUN (8H)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRUN_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRUN_8H.html)     1        -     -     1     u11-14

 SQSHRUN (4S)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRUN_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRUN_4S.html)     1        -     -     1     u11-14

 SQSHRUN (2D)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRUN_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRUN_2D.html)     1        -     -     1     u11-14

SQSHRUN2                                  3          0.25     1        -     -     1     u11-14

 SQSHRUN2 (8H)                            [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRUN2_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRUN2_8H.html)     1        -     -     1     u11-14

 SQSHRUN2 (4S)                            [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRUN2_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRUN2_4S.html)     1        -     -     1     u11-14

 SQSHRUN2 (2D)                            [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRUN2_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSHRUN2_2D.html)     1        -     -     1     u11-14

SQSUB                                     3          0.25     1        -     -     1     u11-14

 SQSUB (scalar, B)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQSUB_s_B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSUB_s_B.html)     1        -     -     1     u11-14

 SQSUB (scalar, H)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQSUB_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSUB_s_H.html)     1        -     -     1     u11-14

 SQSUB (scalar, S)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQSUB_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSUB_s_S.html)     1        -     -     1     u11-14

 SQSUB (scalar, D)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQSUB_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSUB_s_D.html)     1        -     -     1     u11-14

 SQSUB (vector, 8B)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQSUB_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSUB_v_8B.html)     1        -     -     1     u11-14

 SQSUB (vector, 16B)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQSUB_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSUB_v_16B.html)     1        -     -     1     u11-14

 SQSUB (vector, 4H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQSUB_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSUB_v_4H.html)     1        -     -     1     u11-14

 SQSUB (vector, 8H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQSUB_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSUB_v_8H.html)     1        -     -     1     u11-14

 SQSUB (vector, 2S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQSUB_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSUB_v_2S.html)     1        -     -     1     u11-14

 SQSUB (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQSUB_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSUB_v_4S.html)     1        -     -     1     u11-14

 SQSUB (vector, 2D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQSUB_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQSUB_v_2D.html)     1        -     -     1     u11-14

SQXTN                                     3          0.25     1        -     -     1     u11-14

 SQXTN (H)                                [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTN_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTN_H.html)     1        -     -     1     u11-14

 SQXTN (S)                                [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTN_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTN_S.html)     1        -     -     1     u11-14

 SQXTN (D)                                [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTN_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTN_D.html)     1        -     -     1     u11-14

 SQXTN (8H)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTN_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTN_8H.html)     1        -     -     1     u11-14

 SQXTN (4S)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTN_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTN_4S.html)     1        -     -     1     u11-14

 SQXTN (2D)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTN_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTN_2D.html)     1        -     -     1     u11-14

SQXTN2                                    3          0.25     1        -     -     1     u11-14

 SQXTN2 (8H)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTN2_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTN2_8H.html)     1        -     -     1     u11-14

 SQXTN2 (4S)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTN2_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTN2_4S.html)     1        -     -     1     u11-14

 SQXTN2 (2D)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTN2_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTN2_2D.html)     1        -     -     1     u11-14

SQXTUN                                    3          0.25     1        -     -     1     u11-14

 SQXTUN (H)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTUN_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTUN_H.html)     1        -     -     1     u11-14

 SQXTUN (S)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTUN_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTUN_S.html)     1        -     -     1     u11-14

 SQXTUN (D)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTUN_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTUN_D.html)     1        -     -     1     u11-14

 SQXTUN (8H)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTUN_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTUN_8H.html)     1        -     -     1     u11-14

 SQXTUN (4S)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTUN_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTUN_4S.html)     1        -     -     1     u11-14

 SQXTUN (2D)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTUN_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTUN_2D.html)     1        -     -     1     u11-14

SQXTUN2                                   3          0.25     1        -     -     1     u11-14

 SQXTUN2 (8H)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTUN2_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTUN2_8H.html)     1        -     -     1     u11-14

 SQXTUN2 (4S)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTUN2_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTUN2_4S.html)     1        -     -     1     u11-14

 SQXTUN2 (2D)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTUN2_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SQXTUN2_2D.html)     1        -     -     1     u11-14

SRHADD                                    2          0.25     1        -     -     1     u11-14

 SRHADD (vector, 8B)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SRHADD_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRHADD_v_8B.html)     1        -     -     1     u11-14

 SRHADD (vector, 16B)                     [2](https://dougallj.github.io/applecpu/measurements/firestorm/SRHADD_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRHADD_v_16B.html)     1        -     -     1     u11-14

 SRHADD (vector, 4H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SRHADD_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRHADD_v_4H.html)     1        -     -     1     u11-14

 SRHADD (vector, 8H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SRHADD_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRHADD_v_8H.html)     1        -     -     1     u11-14

 SRHADD (vector, 2S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SRHADD_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRHADD_v_2S.html)     1        -     -     1     u11-14

 SRHADD (vector, 4S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SRHADD_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRHADD_v_4S.html)     1        -     -     1     u11-14

SRI                                       2          0.25     1        -     -     1     u11-14

 SRI (vector, 8B)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/SRI_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRI_v_8B.html)     1        -     -     1     u11-14

 SRI (vector, 16B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SRI_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRI_v_16B.html)     1        -     -     1     u11-14

 SRI (vector, 4H)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/SRI_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRI_v_4H.html)     1        -     -     1     u11-14

 SRI (vector, 8H)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/SRI_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRI_v_8H.html)     1        -     -     1     u11-14

 SRI (vector, 2S)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/SRI_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRI_v_2S.html)     1        -     -     1     u11-14

 SRI (vector, 4S)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/SRI_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRI_v_4S.html)     1        -     -     1     u11-14

 SRI (vector, 2D)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/SRI_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRI_v_2D.html)     1        -     -     1     u11-14

 SRI (vector, D)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/SRI_v_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRI_v_D.html)     1        -     -     1     u11-14

SRSHL                                     3          0.25     1        -     -     1     u11-14

 SRSHL (vector, 8B)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHL_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHL_v_8B.html)     1        -     -     1     u11-14

 SRSHL (vector, 16B)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHL_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHL_v_16B.html)     1        -     -     1     u11-14

 SRSHL (vector, 4H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHL_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHL_v_4H.html)     1        -     -     1     u11-14

 SRSHL (vector, 8H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHL_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHL_v_8H.html)     1        -     -     1     u11-14

 SRSHL (vector, 2S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHL_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHL_v_2S.html)     1        -     -     1     u11-14

 SRSHL (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHL_v_4S.html)     1        -     -     1     u11-14

 SRSHL (vector, 2D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHL_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHL_v_2D.html)     1        -     -     1     u11-14

 SRSHL (vector, D)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHL_v_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHL_v_D.html)     1        -     -     1     u11-14

SRSHR                                     3          0.25     1        -     -     1     u11-14

 SRSHR (vector, 8B)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHR_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHR_v_8B.html)     1        -     -     1     u11-14

 SRSHR (vector, 16B)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHR_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHR_v_16B.html)     1        -     -     1     u11-14

 SRSHR (vector, 4H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHR_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHR_v_4H.html)     1        -     -     1     u11-14

 SRSHR (vector, 8H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHR_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHR_v_8H.html)     1        -     -     1     u11-14

 SRSHR (vector, 2S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHR_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHR_v_2S.html)     1        -     -     1     u11-14

 SRSHR (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHR_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHR_v_4S.html)     1        -     -     1     u11-14

 SRSHR (vector, 2D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHR_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHR_v_2D.html)     1        -     -     1     u11-14

 SRSHR (vector, D)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHR_v_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRSHR_v_D.html)     1        -     -     1     u11-14

SRSRA                                     3          0.25     1        -     -     1     u11-14

 SRSRA (vector, 8B)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SRSRA_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRSRA_v_8B.html)     1        -     -     1     u11-14

 SRSRA (vector, 16B)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SRSRA_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRSRA_v_16B.html)     1        -     -     1     u11-14

 SRSRA (vector, 4H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SRSRA_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRSRA_v_4H.html)     1        -     -     1     u11-14

 SRSRA (vector, 8H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SRSRA_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRSRA_v_8H.html)     1        -     -     1     u11-14

 SRSRA (vector, 2S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SRSRA_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRSRA_v_2S.html)     1        -     -     1     u11-14

 SRSRA (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SRSRA_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRSRA_v_4S.html)     1        -     -     1     u11-14

 SRSRA (vector, 2D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SRSRA_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRSRA_v_2D.html)     1        -     -     1     u11-14

 SRSRA (vector, D)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SRSRA_v_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SRSRA_v_D.html)     1        -     -     1     u11-14

SSHL                                      2          0.25     1        -     -     1     u11-14

 SSHL (vector, 8B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSHL_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSHL_v_8B.html)     1        -     -     1     u11-14

 SSHL (vector, 16B)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSHL_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSHL_v_16B.html)     1        -     -     1     u11-14

 SSHL (vector, 4H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSHL_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSHL_v_4H.html)     1        -     -     1     u11-14

 SSHL (vector, 8H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSHL_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSHL_v_8H.html)     1        -     -     1     u11-14

 SSHL (vector, 2S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSHL_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSHL_v_2S.html)     1        -     -     1     u11-14

 SSHL (vector, 4S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSHL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSHL_v_4S.html)     1        -     -     1     u11-14

 SSHL (vector, 2D)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSHL_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSHL_v_2D.html)     1        -     -     1     u11-14

 SSHL (vector, D)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSHL_v_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSHL_v_D.html)     1        -     -     1     u11-14

SSHLL                                     2          0.25     1        -     -     1     u11-14

 SSHLL (8H)                               [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSHLL_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSHLL_8H.html)     1        -     -     1     u11-14

 SSHLL (4S)                               [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSHLL_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSHLL_4S.html)     1        -     -     1     u11-14

 SSHLL (2D)                               [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSHLL_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSHLL_2D.html)     1        -     -     1     u11-14

SSHLL2                                    2          0.25     1        -     -     1     u11-14

 SSHLL2 (8H)                              [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSHLL2_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSHLL2_8H.html)     1        -     -     1     u11-14

 SSHLL2 (4S)                              [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSHLL2_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSHLL2_4S.html)     1        -     -     1     u11-14

 SSHLL2 (2D)                              [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSHLL2_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSHLL2_2D.html)     1        -     -     1     u11-14

SSHR                                      2          0.25     1        -     -     1     u11-14

 SSHR (vector, 8B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSHR_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSHR_v_8B.html)     1        -     -     1     u11-14

 SSHR (vector, 16B)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSHR_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSHR_v_16B.html)     1        -     -     1     u11-14

 SSHR (vector, 4H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSHR_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSHR_v_4H.html)     1        -     -     1     u11-14

 SSHR (vector, 8H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSHR_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSHR_v_8H.html)     1        -     -     1     u11-14

 SSHR (vector, 2S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSHR_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSHR_v_2S.html)     1        -     -     1     u11-14

 SSHR (vector, 4S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSHR_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSHR_v_4S.html)     1        -     -     1     u11-14

 SSHR (vector, 2D)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSHR_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSHR_v_2D.html)     1        -     -     1     u11-14

 SSHR (vector, D)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSHR_v_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSHR_v_D.html)     1        -     -     1     u11-14

SSRA                                      3          0.25     1        -     -     1     u11-14

 SSRA (vector, 8B)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SSRA_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSRA_v_8B.html)     1        -     -     1     u11-14

 SSRA (vector, 16B)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SSRA_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSRA_v_16B.html)     1        -     -     1     u11-14

 SSRA (vector, 4H)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SSRA_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSRA_v_4H.html)     1        -     -     1     u11-14

 SSRA (vector, 8H)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SSRA_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSRA_v_8H.html)     1        -     -     1     u11-14

 SSRA (vector, 2S)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SSRA_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSRA_v_2S.html)     1        -     -     1     u11-14

 SSRA (vector, 4S)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SSRA_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSRA_v_4S.html)     1        -     -     1     u11-14

 SSRA (vector, 2D)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/SSRA_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSRA_v_2D.html)     1        -     -     1     u11-14

 SSRA (vector, D)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/SSRA_v_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSRA_v_D.html)     1        -     -     1     u11-14

SSUBL                                     2          0.25     1        -     -     1     u11-14

 SSUBL (vector, 8H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSUBL_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSUBL_v_8H.html)     1        -     -     1     u11-14

 SSUBL (vector, 4S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSUBL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSUBL_v_4S.html)     1        -     -     1     u11-14

 SSUBL (vector, 2D)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSUBL_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSUBL_v_2D.html)     1        -     -     1     u11-14

SSUBL2                                    2          0.25     1        -     -     1     u11-14

 SSUBL2 (vector, 8H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSUBL2_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSUBL2_v_8H.html)     1        -     -     1     u11-14

 SSUBL2 (vector, 4S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSUBL2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSUBL2_v_4S.html)     1        -     -     1     u11-14

 SSUBL2 (vector, 2D)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSUBL2_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSUBL2_v_2D.html)     1        -     -     1     u11-14

SSUBW                                     2          0.25     1        -     -     1     u11-14

 SSUBW (vector, 8H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSUBW_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSUBW_v_8H.html)     1        -     -     1     u11-14

 SSUBW (vector, 4S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSUBW_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSUBW_v_4S.html)     1        -     -     1     u11-14

 SSUBW (vector, 2D)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSUBW_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSUBW_v_2D.html)     1        -     -     1     u11-14

SSUBW2                                    2          0.25     1        -     -     1     u11-14

 SSUBW2 (vector, 8H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSUBW2_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSUBW2_v_8H.html)     1        -     -     1     u11-14

 SSUBW2 (vector, 4S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSUBW2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSUBW2_v_4S.html)     1        -     -     1     u11-14

 SSUBW2 (vector, 2D)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/SSUBW2_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SSUBW2_v_2D.html)     1        -     -     1     u11-14

ST1 (multiple, 1 reg)                                0.5      1        -     1     -     u7/8

 ST1 (multiple, 1 reg, 8B)                [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_1_reg_8B.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_1_reg_8B.html)      1        -     1     -     u7/8

 ST1 (multiple, 1 reg, 4H)                [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_1_reg_4H.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_1_reg_4H.html)      1        -     1     -     u7/8

 ST1 (multiple, 1 reg, 2S)                [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_1_reg_2S.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_1_reg_2S.html)      1        -     1     -     u7/8

 ST1 (multiple, 1 reg, 1D)                [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_1_reg_1D.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_1_reg_1D.html)      1        -     1     -     u7/8

 ST1 (multiple, 1 reg, 16B)               [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_1_reg_16B.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_1_reg_16B.html)      1        -     1     -     u7/8

 ST1 (multiple, 1 reg, 8H)                [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_1_reg_8H.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_1_reg_8H.html)      1        -     1     -     u7/8

 ST1 (multiple, 1 reg, 4S)                [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_1_reg_4S.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_1_reg_4S.html)      1        -     1     -     u7/8

 ST1 (multiple, 1 reg, 2D)                [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_1_reg_2D.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_1_reg_2D.html)      1        -     1     -     u7/8

ST1 (multiple, 2 regs, half)                         0.5      2        -     1     1

 ST1 (multiple, 2 regs, 8B)               [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_2_regs_8B.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_2_regs_8B.html)      2        -     1     1

 ST1 (multiple, 2 regs, 4H)               [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_2_regs_4H.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_2_regs_4H.html)      2        -     1     1

 ST1 (multiple, 2 regs, 2S)               [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_2_regs_2S.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_2_regs_2S.html)      2        -     1     1

 ST1 (multiple, 2 regs, 1D)               [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_2_regs_1D.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_2_regs_1D.html)      2        -     1     1

ST1 (multiple, 2 regs, full)                         1        2        -     2     -     2\*u7/8

 ST1 (multiple, 2 regs, 16B)              [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_2_regs_16B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_2_regs_16B.html)        2        -     2     -     2\*u7/8

 ST1 (multiple, 2 regs, 8H)               [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_2_regs_8H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_2_regs_8H.html)        2        -     2     -     2\*u7/8

 ST1 (multiple, 2 regs, 4S)               [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_2_regs_4S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_2_regs_4S.html)        2        -     2     -     2\*u7/8

 ST1 (multiple, 2 regs, 2D)               [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_2_regs_2D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_2_regs_2D.html)        2        -     2     -     2\*u7/8

ST1 (multiple, 3 regs, half)                         1        3        -     2     1

 ST1 (multiple, 3 regs, 8B)               [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_3_regs_8B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_3_regs_8B.html)        3        -     2     1

 ST1 (multiple, 3 regs, 4H)               [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_3_regs_4H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_3_regs_4H.html)        3        -     2     1

 ST1 (multiple, 3 regs, 2S)               [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_3_regs_2S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_3_regs_2S.html)        3        -     2     1

 ST1 (multiple, 3 regs, 1D)               [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_3_regs_1D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_3_regs_1D.html)        3        -     2     1

ST1 (multiple, 3 regs, full)                         1.5      3        -     3     -

 ST1 (multiple, 3 regs, 16B)              [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_3_regs_16B.html)           [1.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_3_regs_16B.html)      3        -     3     -

 ST1 (multiple, 3 regs, 8H)               [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_3_regs_8H.html)           [1.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_3_regs_8H.html)      3        -     3     -

 ST1 (multiple, 3 regs, 4S)               [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_3_regs_4S.html)           [1.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_3_regs_4S.html)      3        -     3     -

 ST1 (multiple, 3 regs, 2D)               [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_3_regs_2D.html)           [1.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_3_regs_2D.html)      3        -     3     -

ST1 (multiple, 4 regs, half)                         1        4        -     2     2

 ST1 (multiple, 4 regs, 8B)               [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_4_regs_8B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_4_regs_8B.html)        4        -     2     2

 ST1 (multiple, 4 regs, 4H)               [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_4_regs_4H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_4_regs_4H.html)        4        -     2     2

 ST1 (multiple, 4 regs, 2S)               [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_4_regs_2S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_4_regs_2S.html)        4        -     2     2

 ST1 (multiple, 4 regs, 1D)               [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_4_regs_1D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_4_regs_1D.html)        4        -     2     2

ST1 (multiple, 4 regs, full)                         2        4        -     4     -

 ST1 (multiple, 4 regs, 16B)              [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_4_regs_16B.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_4_regs_16B.html)        4        -     4     -

 ST1 (multiple, 4 regs, 8H)               [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_4_regs_8H.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_4_regs_8H.html)        4        -     4     -

 ST1 (multiple, 4 regs, 4S)               [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_4_regs_4S.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_4_regs_4S.html)        4        -     4     -

 ST1 (multiple, 4 regs, 2D)               [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_4_regs_2D.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_4_regs_2D.html)        4        -     4     -

ST1 (multiple, post-index, 1 reg, half)              1        1        1     1     -

 ST1 (multiple, post-index, 1 reg, 8B)    [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_1_reg_8B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_1_reg_8B.html)        1        1     1     -

 ST1 (multiple, post-index, 1 reg, 4H)    [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_1_reg_4H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_1_reg_4H.html)        1        1     1     -

 ST1 (multiple, post-index, 1 reg, 2S)    [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_1_reg_2S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_1_reg_2S.html)        1        1     1     -

 ST1 (multiple, post-index, 1 reg, 1D)    [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_1_reg_1D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_1_reg_1D.html)        1        1     1     -

ST1 (multiple, post-index, 1 reg, full)              1        1        1     1     -

 ST1 (multiple, post-index, 1 reg, 16B)   [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_1_reg_16B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_1_reg_16B.html)        1        1     1     -

 ST1 (multiple, post-index, 1 reg, 8H)    [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_1_reg_8H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_1_reg_8H.html)        1        1     1     -

 ST1 (multiple, post-index, 1 reg, 4S)    [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_1_reg_4S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_1_reg_4S.html)        1        1     1     -

 ST1 (multiple, post-index, 1 reg, 2D)    [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_1_reg_2D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_1_reg_2D.html)        1        1     1     -

ST1 (multiple, post-index, 2 regs, half)             1        2        1     1     1

 ST1 (multiple, post-index, 2 regs, 8B)   [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_2_regs_8B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_2_regs_8B.html)        2        1     1     1

 ST1 (multiple, post-index, 2 regs, 4H)   [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_2_regs_4H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_2_regs_4H.html)        2        1     1     1

 ST1 (multiple, post-index, 2 regs, 2S)   [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_2_regs_2S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_2_regs_2S.html)        2        1     1     1

 ST1 (multiple, post-index, 2 regs, 1D)   [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_2_regs_1D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_2_regs_1D.html)        2        1     1     1

ST1 (multiple, post-index, 2 regs, full)             1        2        1     2     -

 ST1 (multiple, post-index, 2 regs, 16B)  [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_2_regs_16B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_2_regs_16B.html)        2        1     2     -

 ST1 (multiple, post-index, 2 regs, 8H)   [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_2_regs_8H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_2_regs_8H.html)        2        1     2     -

 ST1 (multiple, post-index, 2 regs, 4S)   [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_2_regs_4S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_2_regs_4S.html)        2        1     2     -

 ST1 (multiple, post-index, 2 regs, 2D)   [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_2_regs_2D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_2_regs_2D.html)        2        1     2     -

ST1 (multiple, post-index, 3 regs, half)             1        3        1     2     1

 ST1 (multiple, post-index, 3 regs, 8B)   [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_3_regs_8B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_3_regs_8B.html)        3        1     2     1

 ST1 (multiple, post-index, 3 regs, 4H)   [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_3_regs_4H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_3_regs_4H.html)        3        1     2     1

 ST1 (multiple, post-index, 3 regs, 2S)   [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_3_regs_2S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_3_regs_2S.html)        3        1     2     1

 ST1 (multiple, post-index, 3 regs, 1D)   [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_3_regs_1D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_3_regs_1D.html)        3        1     2     1

ST1 (multiple, post-index, 3 regs, full)             1.5      3        1     3     -

 ST1 (multiple, post-index, 3 regs, 16B)  [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_3_regs_16B.html)           [1.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_3_regs_16B.html)      3        1     3     -

 ST1 (multiple, post-index, 3 regs, 8H)   [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_3_regs_8H.html)           [1.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_3_regs_8H.html)      3        1     3     -

 ST1 (multiple, post-index, 3 regs, 4S)   [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_3_regs_4S.html)           [1.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_3_regs_4S.html)      3        1     3     -

 ST1 (multiple, post-index, 3 regs, 2D)   [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_3_regs_2D.html)           [1.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_3_regs_2D.html)      3        1     3     -

ST1 (multiple, post-index, 4 regs, half)             1        4        1     2     2

 ST1 (multiple, post-index, 4 regs, 8B)   [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_4_regs_8B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_4_regs_8B.html)        4        1     2     2

 ST1 (multiple, post-index, 4 regs, 4H)   [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_4_regs_4H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_4_regs_4H.html)        4        1     2     2

 ST1 (multiple, post-index, 4 regs, 2S)   [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_4_regs_2S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_4_regs_2S.html)        4        1     2     2

 ST1 (multiple, post-index, 4 regs, 1D)   [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_4_regs_1D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_4_regs_1D.html)        4        1     2     2

ST1 (multiple, post-index, 4 regs, full)             2        4        1     4     -

 ST1 (multiple, post-index, 4 regs, 16B)  [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_4_regs_16B.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_4_regs_16B.html)        4        1     4     -

 ST1 (multiple, post-index, 4 regs, 8H)   [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_4_regs_8H.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_4_regs_8H.html)        4        1     4     -

 ST1 (multiple, post-index, 4 regs, 4S)   [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_4_regs_4S.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_4_regs_4S.html)        4        1     4     -

 ST1 (multiple, post-index, 4 regs, 2D)   [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_4_regs_2D.html)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_multi_post_4_regs_2D.html)        4        1     4     -

ST1 (single)                                         0.5      2        -     1     1

 ST1 (single, B)                          [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_single_B.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_single_B.html)      2        -     1     1

 ST1 (single, H)                          [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_single_H.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_single_H.html)      2        -     1     1

 ST1 (single, S)                          [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_single_S.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_single_S.html)      2        -     1     1

 ST1 (single, D)                          [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_single_D.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_single_D.html)      2        -     1     1

ST1 (single, post-index)                             1        2        1     1     1

 ST1 (single, post-index, B)              [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_single_post_B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_single_post_B.html)        2        1     1     1

 ST1 (single, post-index, H)              [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_single_post_H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_single_post_H.html)        2        1     1     1

 ST1 (single, post-index, S)              [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_single_post_S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_single_post_S.html)        2        1     1     1

 ST1 (single, post-index, D)              [](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_single_post_D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST1_single_post_D.html)        2        1     1     1

ST2 (multiple, half)                                 0.5      2        -     1     1

 ST2 (multiple, 8B)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_multi_8B.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_multi_8B.html)      2        -     1     1

 ST2 (multiple, 4H)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_multi_4H.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_multi_4H.html)      2        -     1     1

 ST2 (multiple, 2S)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_multi_2S.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_multi_2S.html)      2        -     1     1

ST2 (multiple, full)                                 1        4        -     2     2

 ST2 (multiple, 16B)                      [](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_multi_16B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_multi_16B.html)        4        -     2     2

 ST2 (multiple, 8H)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_multi_8H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_multi_8H.html)        4        -     2     2

 ST2 (multiple, 4S)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_multi_4S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_multi_4S.html)        4        -     2     2

 ST2 (multiple, 2D)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_multi_2D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_multi_2D.html)        4        -     2     2

ST2 (multiple, post-index, half)                     1        2        1     1     1

 ST2 (multiple, post-index, 8B)           [](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_multi_post_8B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_multi_post_8B.html)        2        1     1     1

 ST2 (multiple, post-index, 4H)           [](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_multi_post_4H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_multi_post_4H.html)        2        1     1     1

 ST2 (multiple, post-index, 2S)           [](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_multi_post_2S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_multi_post_2S.html)        2        1     1     1

ST2 (multiple, post-index, full)                     1        4        1     2     2

 ST2 (multiple, post-index, 16B)          [](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_multi_post_16B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_multi_post_16B.html)        4        1     2     2

 ST2 (multiple, post-index, 8H)           [](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_multi_post_8H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_multi_post_8H.html)        4        1     2     2

 ST2 (multiple, post-index, 4S)           [](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_multi_post_4S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_multi_post_4S.html)        4        1     2     2

 ST2 (multiple, post-index, 2D)           [](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_multi_post_2D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_multi_post_2D.html)        4        1     2     2

ST2 (single)                                         0.5      2        -     1     1

 ST2 (single, B)                          [](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_single_B.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_single_B.html)      2        -     1     1

 ST2 (single, H)                          [](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_single_H.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_single_H.html)      2        -     1     1

 ST2 (single, S)                          [](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_single_S.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_single_S.html)      2        -     1     1

 ST2 (single, D)                          [](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_single_D.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_single_D.html)      2        -     1     1

ST2 (single, post-index)                             1        2        1     1     1

 ST2 (single, post-index, B)              [](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_single_post_B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_single_post_B.html)        2        1     1     1

 ST2 (single, post-index, H)              [](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_single_post_H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_single_post_H.html)        2        1     1     1

 ST2 (single, post-index, S)              [](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_single_post_S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_single_post_S.html)        2        1     1     1

 ST2 (single, post-index, D)              [](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_single_post_D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST2_single_post_D.html)        2        1     1     1

ST3 (multiple, half)                                 1        4        -     2     2

 ST3 (multiple, 8B)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_multi_8B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_multi_8B.html)        4        -     2     2

 ST3 (multiple, 4H)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_multi_4H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_multi_4H.html)        4        -     2     2

 ST3 (multiple, 2S)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_multi_2S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_multi_2S.html)        4        -     2     2

ST3 (multiple, full)                                 1.5      6        -     3     3

 ST3 (multiple, 16B)                      [](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_multi_16B.html)           [1.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_multi_16B.html)      6        -     3     3

 ST3 (multiple, 8H)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_multi_8H.html)           [1.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_multi_8H.html)      6        -     3     3

 ST3 (multiple, 4S)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_multi_4S.html)           [1.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_multi_4S.html)      6        -     3     3

 ST3 (multiple, 2D)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_multi_2D.html)           [1.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_multi_2D.html)      6        -     3     3

ST3 (multiple, post-index, half)                     1        4        1     2     2

 ST3 (multiple, post-index, 8B)           [](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_multi_post_8B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_multi_post_8B.html)        4        1     2     2

 ST3 (multiple, post-index, 4H)           [](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_multi_post_4H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_multi_post_4H.html)        4        1     2     2

 ST3 (multiple, post-index, 2S)           [](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_multi_post_2S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_multi_post_2S.html)        4        1     2     2

ST3 (multiple, post-index, full)                     1.5      6        1     3     3

 ST3 (multiple, post-index, 16B)          [](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_multi_post_16B.html)           [1.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_multi_post_16B.html)      6        1     3     3

 ST3 (multiple, post-index, 8H)           [](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_multi_post_8H.html)           [1.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_multi_post_8H.html)      6        1     3     3

 ST3 (multiple, post-index, 4S)           [](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_multi_post_4S.html)           [1.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_multi_post_4S.html)      6        1     3     3

 ST3 (multiple, post-index, 2D)           [](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_multi_post_2D.html)           [1.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_multi_post_2D.html)      6        1     3     3

ST3 (single, B)                           [](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_single_B.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_single_B.html)      2        -     1     1

ST3 (single, H)                           [](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_single_H.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_single_H.html)      2        -     1     1

ST3 (single, S)                           [](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_single_S.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_single_S.html)      2        -     1     1

ST3 (single, D)                           [](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_single_D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_single_D.html)        4        -     2     2

ST3 (single, post-index, B)               [](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_single_post_B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_single_post_B.html)        2        1     1     1

ST3 (single, post-index, H)               [](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_single_post_H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_single_post_H.html)        2        1     1     1

ST3 (single, post-index, S)               [](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_single_post_S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_single_post_S.html)        2        1     1     1

ST3 (single, post-index, D)               [](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_single_post_D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST3_single_post_D.html)        4        1     2     2

ST4 (multiple, half)                                 1.263    6        -     2     4

 ST4 (multiple, 8B)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_multi_8B.html)           [1.263](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_multi_8B.html)    6        -     2     4

 ST4 (multiple, 4H)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_multi_4H.html)           [1.263](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_multi_4H.html)    6        -     2     4

 ST4 (multiple, 2S)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_multi_2S.html)           [1.263](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_multi_2S.html)    6        -     2     4

ST4 (multiple, 16B)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_multi_16B.html)           [2.496](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_multi_16B.html)    12       -     4     8

ST4 (multiple, 8H)                        [](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_multi_8H.html)           [2.498](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_multi_8H.html)    12       -     4     8

ST4 (multiple, 4S)                        [](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_multi_4S.html)           [2.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_multi_4S.html)      12       -     4     8

ST4 (multiple, 2D)                        [](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_multi_2D.html)           [2.5](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_multi_2D.html)      12       -     4     8

ST4 (multiple, post-index, 8B)            [](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_multi_post_8B.html)           [1.263](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_multi_post_8B.html)    6        1     2     4

ST4 (multiple, post-index, 4H)            [](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_multi_post_4H.html)           [1.267](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_multi_post_4H.html)    6        1     2     4

ST4 (multiple, post-index, 2S)            [](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_multi_post_2S.html)           [1.264](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_multi_post_2S.html)    6        1     2     4

ST4 (multiple, post-index, 16B)           [](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_multi_post_16B.html)           [2.497](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_multi_post_16B.html)    12       1     4     8

ST4 (multiple, post-index, 8H)            [](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_multi_post_8H.html)           [2.501](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_multi_post_8H.html)    12       1     4     8

ST4 (multiple, post-index, 4S)            [](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_multi_post_4S.html)           [2.497](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_multi_post_4S.html)    12       1     4     8

ST4 (multiple, post-index, 2D)            [](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_multi_post_2D.html)           [2.498](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_multi_post_2D.html)    12       1     4     8

ST4 (single, B)                           [](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_single_B.html)           [0.564](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_single_B.html)    3        -     1     2

ST4 (single, H)                           [](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_single_H.html)           [0.564](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_single_H.html)    3        -     1     2

ST4 (single, S)                           [](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_single_S.html)           [0.564](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_single_S.html)    3        -     1     2

ST4 (single, D)                           [](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_single_D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_single_D.html)        4        -     2     2

ST4 (single, post-index, B)               [](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_single_post_B.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_single_post_B.html)        3        1     1     2

ST4 (single, post-index, H)               [](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_single_post_H.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_single_post_H.html)        3        1     1     2

ST4 (single, post-index, S)               [](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_single_post_S.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_single_post_S.html)        3        1     1     2

ST4 (single, post-index, D)               [](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_single_post_D.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/ST4_single_post_D.html)        4        1     2     2

STNP (S)                                  [](https://dougallj.github.io/applecpu/measurements/firestorm/STNP_S.html)           [0.519](https://dougallj.github.io/applecpu/measurements/firestorm/STNP_S.html)    2        -     1     1

STNP (D)                                  [](https://dougallj.github.io/applecpu/measurements/firestorm/STNP_D.html)           [0.519](https://dougallj.github.io/applecpu/measurements/firestorm/STNP_D.html)    2        -     1     1

STNP (Q)                                  [](https://dougallj.github.io/applecpu/measurements/firestorm/STNP_Q.html)           [1.037](https://dougallj.github.io/applecpu/measurements/firestorm/STNP_Q.html)    2        -     2     -

STNP (signed offset, S)                   [](https://dougallj.github.io/applecpu/measurements/firestorm/STNP_signed_off_S.html)           [0.519](https://dougallj.github.io/applecpu/measurements/firestorm/STNP_signed_off_S.html)    2        -     1     1

STNP (signed offset, D)                   [](https://dougallj.github.io/applecpu/measurements/firestorm/STNP_signed_off_D.html)           [0.519](https://dougallj.github.io/applecpu/measurements/firestorm/STNP_signed_off_D.html)    2        -     1     1

STNP (signed offset, Q)                   [](https://dougallj.github.io/applecpu/measurements/firestorm/STNP_signed_off_Q.html)           [1.037](https://dougallj.github.io/applecpu/measurements/firestorm/STNP_signed_off_Q.html)    2        -     2     -

STP (S)                                   [](https://dougallj.github.io/applecpu/measurements/firestorm/STP_S.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STP_S.html)      2        -     1     1

STP (D)                                   [](https://dougallj.github.io/applecpu/measurements/firestorm/STP_D.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STP_D.html)      2        -     1     1

STP (Q)                                   [](https://dougallj.github.io/applecpu/measurements/firestorm/STP_Q.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/STP_Q.html)        2        -     2     -     2\*u7/8

STP (post-index, S)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/STP_post_S.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STP_post_S.html)      2        1     1     1

STP (post-index, D)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/STP_post_D.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STP_post_D.html)      2        1     1     1

STP (post-index, Q)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/STP_post_Q.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/STP_post_Q.html)        2        1     2     -

STP (pre-index, S)                        [](https://dougallj.github.io/applecpu/measurements/firestorm/STP_pre_S.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STP_pre_S.html)      2        1     1     1

STP (pre-index, D)                        [](https://dougallj.github.io/applecpu/measurements/firestorm/STP_pre_D.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STP_pre_D.html)      2        1     1     1

STP (pre-index, Q)                        [](https://dougallj.github.io/applecpu/measurements/firestorm/STP_pre_Q.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/STP_pre_Q.html)        2        1     2     -

STP (signed offset, S)                    [](https://dougallj.github.io/applecpu/measurements/firestorm/STP_signed_off_S.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STP_signed_off_S.html)      2        -     1     1

STP (signed offset, D)                    [](https://dougallj.github.io/applecpu/measurements/firestorm/STP_signed_off_D.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STP_signed_off_D.html)      2        -     1     1

STP (signed offset, Q)                    [](https://dougallj.github.io/applecpu/measurements/firestorm/STP_signed_off_Q.html)           [1](https://dougallj.github.io/applecpu/measurements/firestorm/STP_signed_off_Q.html)        2        -     2     -     2\*u7/8

STR                                                  0.5      1        -     1     -     u7/8

 STR (S)                                  [](https://dougallj.github.io/applecpu/measurements/firestorm/STR_S.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STR_S.html)      1        -     1     -     u7/8

 STR (D)                                  [](https://dougallj.github.io/applecpu/measurements/firestorm/STR_D.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STR_D.html)      1        -     1     -     u7/8

 STR (Q)                                  [](https://dougallj.github.io/applecpu/measurements/firestorm/STR_Q.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STR_Q.html)      1        -     1     -     u7/8

STR (post-index)                                     0.5      1        1     1     -     u7/8, u1-6?

 STR (post-index, S)                      [](https://dougallj.github.io/applecpu/measurements/firestorm/STR_post_S.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STR_post_S.html)      1        1     1     -     u7/8, u1-6?

 STR (post-index, D)                      [](https://dougallj.github.io/applecpu/measurements/firestorm/STR_post_D.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STR_post_D.html)      1        1     1     -     u7/8, u1-6?

 STR (post-index, Q)                      [](https://dougallj.github.io/applecpu/measurements/firestorm/STR_post_Q.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STR_post_Q.html)      1        1     1     -     u7/8, u1-6?

STR (pre-index)                                      0.5      1        1     1     -     u7/8, u1-6?

 STR (pre-index, S)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/STR_pre_S.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STR_pre_S.html)      1        1     1     -     u7/8, u1-6?

 STR (pre-index, D)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/STR_pre_D.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STR_pre_D.html)      1        1     1     -     u7/8, u1-6?

 STR (pre-index, Q)                       [](https://dougallj.github.io/applecpu/measurements/firestorm/STR_pre_Q.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STR_pre_Q.html)      1        1     1     -     u7/8, u1-6?

STR (signed offset)                                  0.5      1        -     1     -     u7/8

 STR (signed offset, S)                   [](https://dougallj.github.io/applecpu/measurements/firestorm/STR_signed_off_S.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STR_signed_off_S.html)      1        -     1     -     u7/8

 STR (signed offset, D)                   [](https://dougallj.github.io/applecpu/measurements/firestorm/STR_signed_off_D.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STR_signed_off_D.html)      1        -     1     -     u7/8

 STR (signed offset, Q)                   [](https://dougallj.github.io/applecpu/measurements/firestorm/STR_signed_off_Q.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STR_signed_off_Q.html)      1        -     1     -     u7/8

STR (register, S)                         [](https://dougallj.github.io/applecpu/measurements/firestorm/STR_reg_S.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STR_reg_S.html)      1        -     1     -     u7/8

STR (register, D)                         [](https://dougallj.github.io/applecpu/measurements/firestorm/STR_reg_D.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STR_reg_D.html)      1        -     1     -     u7/8

STR (register, Q)                         [](https://dougallj.github.io/applecpu/measurements/firestorm/STR_reg_Q.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STR_reg_Q.html)      1        -     1     -     u7/8

STR (register, uxtw, S)                   [](https://dougallj.github.io/applecpu/measurements/firestorm/STR_reg_uxtw_S.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STR_reg_uxtw_S.html)      1        -     1     -     u7/8

STR (register, uxtw, D)                   [](https://dougallj.github.io/applecpu/measurements/firestorm/STR_reg_uxtw_D.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STR_reg_uxtw_D.html)      1        -     1     -     u7/8

STR (register, uxtw, Q)                   [](https://dougallj.github.io/applecpu/measurements/firestorm/STR_reg_uxtw_Q.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STR_reg_uxtw_Q.html)      1        -     1     -     u7/8

STR (register, sxtw, S)                   [](https://dougallj.github.io/applecpu/measurements/firestorm/STR_reg_sxtw_S.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STR_reg_sxtw_S.html)      1        -     1     -     u7/8

STR (register, sxtw, D)                   [](https://dougallj.github.io/applecpu/measurements/firestorm/STR_reg_sxtw_D.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STR_reg_sxtw_D.html)      1        -     1     -     u7/8

STR (register, sxtw, Q)                   [](https://dougallj.github.io/applecpu/measurements/firestorm/STR_reg_sxtw_Q.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STR_reg_sxtw_Q.html)      1        -     1     -     u7/8

STR (register, lsl, S)                    [](https://dougallj.github.io/applecpu/measurements/firestorm/STR_reg_lsl_S.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STR_reg_lsl_S.html)      1        -     1     -     u7/8

STR (register, lsl, D)                    [](https://dougallj.github.io/applecpu/measurements/firestorm/STR_reg_lsl_D.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STR_reg_lsl_D.html)      1        -     1     -     u7/8

STR (register, lsl, Q)                    [](https://dougallj.github.io/applecpu/measurements/firestorm/STR_reg_lsl_Q.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STR_reg_lsl_Q.html)      2        1     1     -     u1-6?, u7/8

STUR                                                 0.5      1        -     1     -     u7/8

 STUR (S)                                 [](https://dougallj.github.io/applecpu/measurements/firestorm/STUR_S.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STUR_S.html)      1        -     1     -     u7/8

 STUR (D)                                 [](https://dougallj.github.io/applecpu/measurements/firestorm/STUR_D.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STUR_D.html)      1        -     1     -     u7/8

 STUR (Q)                                 [](https://dougallj.github.io/applecpu/measurements/firestorm/STUR_Q.html)           [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/STUR_Q.html)      1        -     1     -     u7/8

SUB                                       2          0.25     1        -     -     1     u11-14

 SUB (vector, 8B)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/SUB_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SUB_v_8B.html)     1        -     -     1     u11-14

 SUB (vector, 16B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/SUB_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SUB_v_16B.html)     1        -     -     1     u11-14

 SUB (vector, 4H)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/SUB_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SUB_v_4H.html)     1        -     -     1     u11-14

 SUB (vector, 8H)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/SUB_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SUB_v_8H.html)     1        -     -     1     u11-14

 SUB (vector, 2S)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/SUB_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SUB_v_2S.html)     1        -     -     1     u11-14

 SUB (vector, 4S)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/SUB_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SUB_v_4S.html)     1        -     -     1     u11-14

 SUB (vector, 2D)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/SUB_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SUB_v_2D.html)     1        -     -     1     u11-14

 SUB (vector, D)                          [2](https://dougallj.github.io/applecpu/measurements/firestorm/SUB_v_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SUB_v_D.html)     1        -     -     1     u11-14

SUBHN                                     3          0.25     1        -     -     1     u11-14

 SUBHN (vector, 8H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SUBHN_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SUBHN_v_8H.html)     1        -     -     1     u11-14

 SUBHN (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SUBHN_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SUBHN_v_4S.html)     1        -     -     1     u11-14

 SUBHN (vector, 2D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SUBHN_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SUBHN_v_2D.html)     1        -     -     1     u11-14

SUBHN2                                    3          0.25     1        -     -     1     u11-14

 SUBHN2 (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SUBHN2_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SUBHN2_v_8H.html)     1        -     -     1     u11-14

 SUBHN2 (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SUBHN2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SUBHN2_v_4S.html)     1        -     -     1     u11-14

 SUBHN2 (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SUBHN2_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SUBHN2_v_2D.html)     1        -     -     1     u11-14

SUQADD                                    3          0.25     1        -     -     1     u11-14

 SUQADD (scalar, B)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SUQADD_s_B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SUQADD_s_B.html)     1        -     -     1     u11-14

 SUQADD (scalar, H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SUQADD_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SUQADD_s_H.html)     1        -     -     1     u11-14

 SUQADD (scalar, S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SUQADD_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SUQADD_s_S.html)     1        -     -     1     u11-14

 SUQADD (scalar, D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/SUQADD_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SUQADD_s_D.html)     1        -     -     1     u11-14

 SUQADD (vector, 8B)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SUQADD_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SUQADD_v_8B.html)     1        -     -     1     u11-14

 SUQADD (vector, 16B)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/SUQADD_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SUQADD_v_16B.html)     1        -     -     1     u11-14

 SUQADD (vector, 4H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SUQADD_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SUQADD_v_4H.html)     1        -     -     1     u11-14

 SUQADD (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SUQADD_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SUQADD_v_8H.html)     1        -     -     1     u11-14

 SUQADD (vector, 2S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SUQADD_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SUQADD_v_2S.html)     1        -     -     1     u11-14

 SUQADD (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SUQADD_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SUQADD_v_4S.html)     1        -     -     1     u11-14

 SUQADD (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/SUQADD_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SUQADD_v_2D.html)     1        -     -     1     u11-14

SXTL                                      2          0.25     1        -     -     1     u11-14

 SXTL (8H)                                [2](https://dougallj.github.io/applecpu/measurements/firestorm/SXTL_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SXTL_8H.html)     1        -     -     1     u11-14

 SXTL (4S)                                [2](https://dougallj.github.io/applecpu/measurements/firestorm/SXTL_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SXTL_4S.html)     1        -     -     1     u11-14

 SXTL (2D)                                [2](https://dougallj.github.io/applecpu/measurements/firestorm/SXTL_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SXTL_2D.html)     1        -     -     1     u11-14

SXTL2                                     2          0.25     1        -     -     1     u11-14

 SXTL2 (8H)                               [2](https://dougallj.github.io/applecpu/measurements/firestorm/SXTL2_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SXTL2_8H.html)     1        -     -     1     u11-14

 SXTL2 (4S)                               [2](https://dougallj.github.io/applecpu/measurements/firestorm/SXTL2_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SXTL2_4S.html)     1        -     -     1     u11-14

 SXTL2 (2D)                               [2](https://dougallj.github.io/applecpu/measurements/firestorm/SXTL2_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/SXTL2_2D.html)     1        -     -     1     u11-14

TBL (single register table)               2          0.25     1        -     -     1     u11-14

 TBL (single register table, 8B)          [2](https://dougallj.github.io/applecpu/measurements/firestorm/TBL_single_reg_table_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/TBL_single_reg_table_8B.html)     1        -     -     1     u11-14

 TBL (single register table, 16B)         [2](https://dougallj.github.io/applecpu/measurements/firestorm/TBL_single_reg_table_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/TBL_single_reg_table_16B.html)     1        -     -     1     u11-14

TBL (two register table)                  2          0.25     1        -     -     1     u11-14

 TBL (two register table, 8B)             [2](https://dougallj.github.io/applecpu/measurements/firestorm/TBL_two_reg_table_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/TBL_two_reg_table_8B.html)     1        -     -     1     u11-14

 TBL (two register table, 16B)            [2](https://dougallj.github.io/applecpu/measurements/firestorm/TBL_two_reg_table_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/TBL_two_reg_table_16B.html)     1        -     -     1     u11-14

TBL (three register table)                \[2;4\]      0.5      2        -     -     2     2\*u11-14

 TBL (three register table, 8B)           [\[2;4\]](https://dougallj.github.io/applecpu/measurements/firestorm/TBL_three_reg_table_8B.html)      [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/TBL_three_reg_table_8B.html)      2        -     -     2     2\*u11-14

 TBL (three register table, 16B)          [\[2;4\]](https://dougallj.github.io/applecpu/measurements/firestorm/TBL_three_reg_table_16B.html)      [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/TBL_three_reg_table_16B.html)      2        -     -     2     2\*u11-14

TBL (four register table)                 4          0.75     3        -     -     3     3\*u11-14

 TBL (four register table, 8B)            [4](https://dougallj.github.io/applecpu/measurements/firestorm/TBL_four_reg_table_8B.html)          [0.75](https://dougallj.github.io/applecpu/measurements/firestorm/TBL_four_reg_table_8B.html)     3        -     -     3     3\*u11-14

 TBL (four register table, 16B)           [4](https://dougallj.github.io/applecpu/measurements/firestorm/TBL_four_reg_table_16B.html)          [0.75](https://dougallj.github.io/applecpu/measurements/firestorm/TBL_four_reg_table_16B.html)     3        -     -     3     3\*u11-14

TBX (single register table)               2          0.25     1        -     -     1     u11-14

 TBX (single register table, 8B)          [2](https://dougallj.github.io/applecpu/measurements/firestorm/TBX_single_reg_table_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/TBX_single_reg_table_8B.html)     1        -     -     1     u11-14

 TBX (single register table, 16B)         [2](https://dougallj.github.io/applecpu/measurements/firestorm/TBX_single_reg_table_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/TBX_single_reg_table_16B.html)     1        -     -     1     u11-14

TBX (two register table)                  \[2;4\]      0.5      2        -     -     2     2\*u11-14

 TBX (two register table, 8B)             [\[2;4\]](https://dougallj.github.io/applecpu/measurements/firestorm/TBX_two_reg_table_8B.html)      [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/TBX_two_reg_table_8B.html)      2        -     -     2     2\*u11-14

 TBX (two register table, 16B)            [\[2;4\]](https://dougallj.github.io/applecpu/measurements/firestorm/TBX_two_reg_table_16B.html)      [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/TBX_two_reg_table_16B.html)      2        -     -     2     2\*u11-14

TBX (three register table)                \[2;4;6\]    0.75     3        -     -     3     3\*u11-14

 TBX (three register table, 8B)           [\[2;4;6\]](https://dougallj.github.io/applecpu/measurements/firestorm/TBX_three_reg_table_8B.html)    [0.75](https://dougallj.github.io/applecpu/measurements/firestorm/TBX_three_reg_table_8B.html)     3        -     -     3     3\*u11-14

 TBX (three register table, 16B)          [\[2;4;6\]](https://dougallj.github.io/applecpu/measurements/firestorm/TBX_three_reg_table_16B.html)    [0.75](https://dougallj.github.io/applecpu/measurements/firestorm/TBX_three_reg_table_16B.html)     3        -     -     3     3\*u11-14

TBX (four register table)                 \[2;4;6;8\]  1        4        -     -     4     4\*u11-14

 TBX (four register table, 8B)            [\[2;4;6;8\]](https://dougallj.github.io/applecpu/measurements/firestorm/TBX_four_reg_table_8B.html)  [1](https://dougallj.github.io/applecpu/measurements/firestorm/TBX_four_reg_table_8B.html)        4        -     -     4     4\*u11-14

 TBX (four register table, 16B)           [\[2;4;6;8\]](https://dougallj.github.io/applecpu/measurements/firestorm/TBX_four_reg_table_16B.html)  [1](https://dougallj.github.io/applecpu/measurements/firestorm/TBX_four_reg_table_16B.html)        4        -     -     4     4\*u11-14

TRN1                                      2          0.25     1        -     -     1     u11-14

 TRN1 (vector, 8B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/TRN1_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/TRN1_v_8B.html)     1        -     -     1     u11-14

 TRN1 (vector, 16B)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/TRN1_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/TRN1_v_16B.html)     1        -     -     1     u11-14

 TRN1 (vector, 4H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/TRN1_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/TRN1_v_4H.html)     1        -     -     1     u11-14

 TRN1 (vector, 8H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/TRN1_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/TRN1_v_8H.html)     1        -     -     1     u11-14

 TRN1 (vector, 2S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/TRN1_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/TRN1_v_2S.html)     1        -     -     1     u11-14

 TRN1 (vector, 4S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/TRN1_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/TRN1_v_4S.html)     1        -     -     1     u11-14

 TRN1 (vector, 2D)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/TRN1_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/TRN1_v_2D.html)     1        -     -     1     u11-14

TRN2                                      2          0.25     1        -     -     1     u11-14

 TRN2 (vector, 8B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/TRN2_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/TRN2_v_8B.html)     1        -     -     1     u11-14

 TRN2 (vector, 16B)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/TRN2_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/TRN2_v_16B.html)     1        -     -     1     u11-14

 TRN2 (vector, 4H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/TRN2_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/TRN2_v_4H.html)     1        -     -     1     u11-14

 TRN2 (vector, 8H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/TRN2_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/TRN2_v_8H.html)     1        -     -     1     u11-14

 TRN2 (vector, 2S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/TRN2_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/TRN2_v_2S.html)     1        -     -     1     u11-14

 TRN2 (vector, 4S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/TRN2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/TRN2_v_4S.html)     1        -     -     1     u11-14

 TRN2 (vector, 2D)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/TRN2_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/TRN2_v_2D.html)     1        -     -     1     u11-14

UABA                                      3          0.25     1        -     -     1     u11-14

 UABA (vector, 8B)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/UABA_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UABA_v_8B.html)     1        -     -     1     u11-14

 UABA (vector, 16B)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UABA_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UABA_v_16B.html)     1        -     -     1     u11-14

 UABA (vector, 4H)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/UABA_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UABA_v_4H.html)     1        -     -     1     u11-14

 UABA (vector, 8H)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/UABA_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UABA_v_8H.html)     1        -     -     1     u11-14

 UABA (vector, 2S)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/UABA_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UABA_v_2S.html)     1        -     -     1     u11-14

 UABA (vector, 4S)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/UABA_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UABA_v_4S.html)     1        -     -     1     u11-14

UABAL                                     3          0.25     1        -     -     1     u11-14

 UABAL (vector, 8H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UABAL_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UABAL_v_8H.html)     1        -     -     1     u11-14

 UABAL (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UABAL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UABAL_v_4S.html)     1        -     -     1     u11-14

 UABAL (vector, 2D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UABAL_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UABAL_v_2D.html)     1        -     -     1     u11-14

UABAL2                                    3          0.25     1        -     -     1     u11-14

 UABAL2 (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UABAL2_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UABAL2_v_8H.html)     1        -     -     1     u11-14

 UABAL2 (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UABAL2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UABAL2_v_4S.html)     1        -     -     1     u11-14

 UABAL2 (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UABAL2_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UABAL2_v_2D.html)     1        -     -     1     u11-14

UABD                                      3          0.25     1        -     -     1     u11-14

 UABD (vector, 8B)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/UABD_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UABD_v_8B.html)     1        -     -     1     u11-14

 UABD (vector, 16B)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UABD_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UABD_v_16B.html)     1        -     -     1     u11-14

 UABD (vector, 4H)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/UABD_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UABD_v_4H.html)     1        -     -     1     u11-14

 UABD (vector, 8H)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/UABD_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UABD_v_8H.html)     1        -     -     1     u11-14

 UABD (vector, 2S)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/UABD_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UABD_v_2S.html)     1        -     -     1     u11-14

 UABD (vector, 4S)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/UABD_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UABD_v_4S.html)     1        -     -     1     u11-14

UABDL                                     3          0.25     1        -     -     1     u11-14

 UABDL (vector, 8H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UABDL_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UABDL_v_8H.html)     1        -     -     1     u11-14

 UABDL (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UABDL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UABDL_v_4S.html)     1        -     -     1     u11-14

 UABDL (vector, 2D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UABDL_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UABDL_v_2D.html)     1        -     -     1     u11-14

UABDL2                                    3          0.25     1        -     -     1     u11-14

 UABDL2 (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UABDL2_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UABDL2_v_8H.html)     1        -     -     1     u11-14

 UABDL2 (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UABDL2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UABDL2_v_4S.html)     1        -     -     1     u11-14

 UABDL2 (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UABDL2_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UABDL2_v_2D.html)     1        -     -     1     u11-14

UADALP                                    3          0.25     1        -     -     1     u11-14

 UADALP (vector, 4H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UADALP_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UADALP_v_4H.html)     1        -     -     1     u11-14

 UADALP (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UADALP_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UADALP_v_8H.html)     1        -     -     1     u11-14

 UADALP (vector, 2S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UADALP_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UADALP_v_2S.html)     1        -     -     1     u11-14

 UADALP (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UADALP_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UADALP_v_4S.html)     1        -     -     1     u11-14

 UADALP (vector, 1D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UADALP_v_1D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UADALP_v_1D.html)     1        -     -     1     u11-14

 UADALP (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UADALP_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UADALP_v_2D.html)     1        -     -     1     u11-14

UADDL                                     2          0.25     1        -     -     1     u11-14

 UADDL (vector, 8H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UADDL_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UADDL_v_8H.html)     1        -     -     1     u11-14

 UADDL (vector, 4S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UADDL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UADDL_v_4S.html)     1        -     -     1     u11-14

 UADDL (vector, 2D)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UADDL_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UADDL_v_2D.html)     1        -     -     1     u11-14

UADDL2                                    2          0.25     1        -     -     1     u11-14

 UADDL2 (vector, 8H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/UADDL2_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UADDL2_v_8H.html)     1        -     -     1     u11-14

 UADDL2 (vector, 4S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/UADDL2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UADDL2_v_4S.html)     1        -     -     1     u11-14

 UADDL2 (vector, 2D)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/UADDL2_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UADDL2_v_2D.html)     1        -     -     1     u11-14

UADDLP                                    2          0.25     1        -     -     1     u11-14

 UADDLP (vector, 4H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/UADDLP_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UADDLP_v_4H.html)     1        -     -     1     u11-14

 UADDLP (vector, 8H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/UADDLP_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UADDLP_v_8H.html)     1        -     -     1     u11-14

 UADDLP (vector, 2S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/UADDLP_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UADDLP_v_2S.html)     1        -     -     1     u11-14

 UADDLP (vector, 4S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/UADDLP_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UADDLP_v_4S.html)     1        -     -     1     u11-14

 UADDLP (vector, 1D)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/UADDLP_v_1D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UADDLP_v_1D.html)     1        -     -     1     u11-14

 UADDLP (vector, 2D)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/UADDLP_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UADDLP_v_2D.html)     1        -     -     1     u11-14

UADDLV                                    3          0.25     1        -     -     1     u11-14

 UADDLV (vector, 8B)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UADDLV_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UADDLV_v_8B.html)     1        -     -     1     u11-14

 UADDLV (vector, 16B)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/UADDLV_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UADDLV_v_16B.html)     1        -     -     1     u11-14

 UADDLV (vector, 4H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UADDLV_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UADDLV_v_4H.html)     1        -     -     1     u11-14

 UADDLV (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UADDLV_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UADDLV_v_8H.html)     1        -     -     1     u11-14

 UADDLV (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UADDLV_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UADDLV_v_4S.html)     1        -     -     1     u11-14

UADDW                                     2          0.25     1        -     -     1     u11-14

 UADDW (vector, 8H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UADDW_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UADDW_v_8H.html)     1        -     -     1     u11-14

 UADDW (vector, 4S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UADDW_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UADDW_v_4S.html)     1        -     -     1     u11-14

 UADDW (vector, 2D)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UADDW_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UADDW_v_2D.html)     1        -     -     1     u11-14

UADDW2                                    2          0.25     1        -     -     1     u11-14

 UADDW2 (vector, 8H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/UADDW2_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UADDW2_v_8H.html)     1        -     -     1     u11-14

 UADDW2 (vector, 4S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/UADDW2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UADDW2_v_4S.html)     1        -     -     1     u11-14

 UADDW2 (vector, 2D)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/UADDW2_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UADDW2_v_2D.html)     1        -     -     1     u11-14

UCVTF (from gpr)                          ≤13        0.333    2        -     1     1     u8-10, u11-14?

 UCVTF (scalar, fixed-point, H from W)    [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_fp_H_from_W.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_fp_H_from_W.html)    2        -     1     1     u8-10, u11-14?

 UCVTF (scalar, fixed-point, S from W)    [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_fp_S_from_W.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_fp_S_from_W.html)    2        -     1     1     u8-10, u11-14?

 UCVTF (scalar, fixed-point, D from W)    [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_fp_D_from_W.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_fp_D_from_W.html)    2        -     1     1     u8-10, u11-14?

 UCVTF (scalar, fixed-point, H from X)    [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_fp_H_from_X.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_fp_H_from_X.html)    2        -     1     1     u8-10, u11-14?

 UCVTF (scalar, fixed-point, S from X)    [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_fp_S_from_X.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_fp_S_from_X.html)    2        -     1     1     u8-10, u11-14?

 UCVTF (scalar, fixed-point, D from X)    [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_fp_D_from_X.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_fp_D_from_X.html)    2        -     1     1     u8-10, u11-14?

 UCVTF (scalar, integer, H from W)        [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_int_H_from_W.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_int_H_from_W.html)    2        -     1     1     u8-10, u11-14?

 UCVTF (scalar, integer, S from W)        [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_int_S_from_W.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_int_S_from_W.html)    2        -     1     1     u8-10, u11-14?

 UCVTF (scalar, integer, D from W)        [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_int_D_from_W.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_int_D_from_W.html)    2        -     1     1     u8-10, u11-14?

 UCVTF (scalar, integer, H from X)        [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_int_H_from_X.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_int_H_from_X.html)    2        -     1     1     u8-10, u11-14?

 UCVTF (scalar, integer, S from X)        [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_int_S_from_X.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_int_S_from_X.html)    2        -     1     1     u8-10, u11-14?

 UCVTF (scalar, integer, D from X)        [≤13](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_int_D_from_X.html)        [0.333](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_int_D_from_X.html)    2        -     1     1     u8-10, u11-14?

UCVTF                                     3          0.25     1        -     -     1     u11-14

 UCVTF (scalar, fixed-point, H from H)    [3](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_fp_H_from_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_fp_H_from_H.html)     1        -     -     1     u11-14

 UCVTF (scalar, fixed-point, S from S)    [3](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_fp_S_from_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_fp_S_from_S.html)     1        -     -     1     u11-14

 UCVTF (scalar, fixed-point, D from D)    [3](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_fp_D_from_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_fp_D_from_D.html)     1        -     -     1     u11-14

 UCVTF (vector, fixed-point, 4H from 4H)  [3](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_v_fp_4H_from_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_v_fp_4H_from_4H.html)     1        -     -     1     u11-14

 UCVTF (vector, fixed-point, 8H from 8H)  [3](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_v_fp_8H_from_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_v_fp_8H_from_8H.html)     1        -     -     1     u11-14

 UCVTF (vector, fixed-point, 2S from 2S)  [3](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_v_fp_2S_from_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_v_fp_2S_from_2S.html)     1        -     -     1     u11-14

 UCVTF (vector, fixed-point, 4S from 4S)  [3](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_v_fp_4S_from_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_v_fp_4S_from_4S.html)     1        -     -     1     u11-14

 UCVTF (vector, fixed-point, 2D from 2D)  [3](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_v_fp_2D_from_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_v_fp_2D_from_2D.html)     1        -     -     1     u11-14

 UCVTF (scalar, integer, H from H)        [3](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_int_H_from_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_int_H_from_H.html)     1        -     -     1     u11-14

 UCVTF (scalar, integer, S from S)        [3](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_int_S_from_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_int_S_from_S.html)     1        -     -     1     u11-14

 UCVTF (scalar, integer, D from D)        [3](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_int_D_from_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_s_int_D_from_D.html)     1        -     -     1     u11-14

 UCVTF (vector, integer, 4H from 4H)      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_v_int_4H_from_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_v_int_4H_from_4H.html)     1        -     -     1     u11-14

 UCVTF (vector, integer, 8H from 8H)      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_v_int_8H_from_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_v_int_8H_from_8H.html)     1        -     -     1     u11-14

 UCVTF (vector, integer, 2S from 2S)      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_v_int_2S_from_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_v_int_2S_from_2S.html)     1        -     -     1     u11-14

 UCVTF (vector, integer, 4S from 4S)      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_v_int_4S_from_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_v_int_4S_from_4S.html)     1        -     -     1     u11-14

 UCVTF (vector, integer, 2D from 2D)      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_v_int_2D_from_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UCVTF_v_int_2D_from_2D.html)     1        -     -     1     u11-14

UDOT                                      3          0.25     1        -     -     1     u11-14

 UDOT (by element, 8B)                    [3](https://dougallj.github.io/applecpu/measurements/firestorm/UDOT_by_el_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UDOT_by_el_8B.html)     1        -     -     1     u11-14

 UDOT (by element, 16B)                   [3](https://dougallj.github.io/applecpu/measurements/firestorm/UDOT_by_el_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UDOT_by_el_16B.html)     1        -     -     1     u11-14

 UDOT (vector, 8B)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/UDOT_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UDOT_v_8B.html)     1        -     -     1     u11-14

 UDOT (vector, 16B)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UDOT_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UDOT_v_16B.html)     1        -     -     1     u11-14

UHADD                                     2          0.25     1        -     -     1     u11-14

 UHADD (vector, 8B)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UHADD_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UHADD_v_8B.html)     1        -     -     1     u11-14

 UHADD (vector, 16B)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/UHADD_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UHADD_v_16B.html)     1        -     -     1     u11-14

 UHADD (vector, 4H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UHADD_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UHADD_v_4H.html)     1        -     -     1     u11-14

 UHADD (vector, 8H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UHADD_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UHADD_v_8H.html)     1        -     -     1     u11-14

 UHADD (vector, 2S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UHADD_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UHADD_v_2S.html)     1        -     -     1     u11-14

 UHADD (vector, 4S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UHADD_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UHADD_v_4S.html)     1        -     -     1     u11-14

UHSUB                                     2          0.25     1        -     -     1     u11-14

 UHSUB (vector, 8B)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UHSUB_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UHSUB_v_8B.html)     1        -     -     1     u11-14

 UHSUB (vector, 16B)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/UHSUB_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UHSUB_v_16B.html)     1        -     -     1     u11-14

 UHSUB (vector, 4H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UHSUB_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UHSUB_v_4H.html)     1        -     -     1     u11-14

 UHSUB (vector, 8H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UHSUB_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UHSUB_v_8H.html)     1        -     -     1     u11-14

 UHSUB (vector, 2S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UHSUB_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UHSUB_v_2S.html)     1        -     -     1     u11-14

 UHSUB (vector, 4S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UHSUB_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UHSUB_v_4S.html)     1        -     -     1     u11-14

UMAX                                      2          0.25     1        -     -     1     u11-14

 UMAX (vector, 8B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/UMAX_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMAX_v_8B.html)     1        -     -     1     u11-14

 UMAX (vector, 16B)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UMAX_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMAX_v_16B.html)     1        -     -     1     u11-14

 UMAX (vector, 4H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/UMAX_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMAX_v_4H.html)     1        -     -     1     u11-14

 UMAX (vector, 8H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/UMAX_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMAX_v_8H.html)     1        -     -     1     u11-14

 UMAX (vector, 2S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/UMAX_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMAX_v_2S.html)     1        -     -     1     u11-14

 UMAX (vector, 4S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/UMAX_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMAX_v_4S.html)     1        -     -     1     u11-14

UMAXP                                     2          0.25     1        -     -     1     u11-14

 UMAXP (vector, 8B)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UMAXP_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMAXP_v_8B.html)     1        -     -     1     u11-14

 UMAXP (vector, 16B)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/UMAXP_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMAXP_v_16B.html)     1        -     -     1     u11-14

 UMAXP (vector, 4H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UMAXP_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMAXP_v_4H.html)     1        -     -     1     u11-14

 UMAXP (vector, 8H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UMAXP_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMAXP_v_8H.html)     1        -     -     1     u11-14

 UMAXP (vector, 2S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UMAXP_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMAXP_v_2S.html)     1        -     -     1     u11-14

 UMAXP (vector, 4S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UMAXP_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMAXP_v_4S.html)     1        -     -     1     u11-14

UMAXV                                     3          0.25     1        -     -     1     u11-14

 UMAXV (vector, 8B)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMAXV_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMAXV_v_8B.html)     1        -     -     1     u11-14

 UMAXV (vector, 16B)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMAXV_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMAXV_v_16B.html)     1        -     -     1     u11-14

 UMAXV (vector, 4H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMAXV_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMAXV_v_4H.html)     1        -     -     1     u11-14

 UMAXV (vector, 8H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMAXV_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMAXV_v_8H.html)     1        -     -     1     u11-14

 UMAXV (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMAXV_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMAXV_v_4S.html)     1        -     -     1     u11-14

UMIN                                      2          0.25     1        -     -     1     u11-14

 UMIN (vector, 8B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/UMIN_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMIN_v_8B.html)     1        -     -     1     u11-14

 UMIN (vector, 16B)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UMIN_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMIN_v_16B.html)     1        -     -     1     u11-14

 UMIN (vector, 4H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/UMIN_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMIN_v_4H.html)     1        -     -     1     u11-14

 UMIN (vector, 8H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/UMIN_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMIN_v_8H.html)     1        -     -     1     u11-14

 UMIN (vector, 2S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/UMIN_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMIN_v_2S.html)     1        -     -     1     u11-14

 UMIN (vector, 4S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/UMIN_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMIN_v_4S.html)     1        -     -     1     u11-14

UMINP                                     2          0.25     1        -     -     1     u11-14

 UMINP (vector, 8B)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UMINP_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMINP_v_8B.html)     1        -     -     1     u11-14

 UMINP (vector, 16B)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/UMINP_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMINP_v_16B.html)     1        -     -     1     u11-14

 UMINP (vector, 4H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UMINP_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMINP_v_4H.html)     1        -     -     1     u11-14

 UMINP (vector, 8H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UMINP_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMINP_v_8H.html)     1        -     -     1     u11-14

 UMINP (vector, 2S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UMINP_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMINP_v_2S.html)     1        -     -     1     u11-14

 UMINP (vector, 4S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UMINP_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMINP_v_4S.html)     1        -     -     1     u11-14

UMINV                                     3          0.25     1        -     -     1     u11-14

 UMINV (vector, 8B)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMINV_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMINV_v_8B.html)     1        -     -     1     u11-14

 UMINV (vector, 16B)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMINV_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMINV_v_16B.html)     1        -     -     1     u11-14

 UMINV (vector, 4H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMINV_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMINV_v_4H.html)     1        -     -     1     u11-14

 UMINV (vector, 8H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMINV_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMINV_v_8H.html)     1        -     -     1     u11-14

 UMINV (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMINV_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMINV_v_4S.html)     1        -     -     1     u11-14

UMLAL                                     3          0.25     1        -     -     1     u11-14

 UMLAL (by element, 4S)                   [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMLAL_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMLAL_by_el_4S.html)     1        -     -     1     u11-14

 UMLAL (by element, 2D)                   [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMLAL_by_el_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMLAL_by_el_2D.html)     1        -     -     1     u11-14

UMLAL2                                    3          0.25     1        -     -     1     u11-14

 UMLAL2 (by element, 4S)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMLAL2_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMLAL2_by_el_4S.html)     1        -     -     1     u11-14

 UMLAL2 (by element, 2D)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMLAL2_by_el_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMLAL2_by_el_2D.html)     1        -     -     1     u11-14

UMLAL                                     3          0.25     1        -     -     1     u11-14

 UMLAL (vector, 8H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMLAL_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMLAL_v_8H.html)     1        -     -     1     u11-14

 UMLAL (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMLAL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMLAL_v_4S.html)     1        -     -     1     u11-14

 UMLAL (vector, 2D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMLAL_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMLAL_v_2D.html)     1        -     -     1     u11-14

UMLAL2                                    3          0.25     1        -     -     1     u11-14

 UMLAL2 (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMLAL2_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMLAL2_v_8H.html)     1        -     -     1     u11-14

 UMLAL2 (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMLAL2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMLAL2_v_4S.html)     1        -     -     1     u11-14

 UMLAL2 (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMLAL2_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMLAL2_v_2D.html)     1        -     -     1     u11-14

UMLSL                                     3          0.25     1        -     -     1     u11-14

 UMLSL (by element, 4S)                   [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMLSL_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMLSL_by_el_4S.html)     1        -     -     1     u11-14

 UMLSL (by element, 2D)                   [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMLSL_by_el_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMLSL_by_el_2D.html)     1        -     -     1     u11-14

UMLSL2                                    3          0.25     1        -     -     1     u11-14

 UMLSL2 (by element, 4S)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMLSL2_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMLSL2_by_el_4S.html)     1        -     -     1     u11-14

 UMLSL2 (by element, 2D)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMLSL2_by_el_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMLSL2_by_el_2D.html)     1        -     -     1     u11-14

UMLSL                                     3          0.25     1        -     -     1     u11-14

 UMLSL (vector, 8H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMLSL_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMLSL_v_8H.html)     1        -     -     1     u11-14

 UMLSL (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMLSL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMLSL_v_4S.html)     1        -     -     1     u11-14

 UMLSL (vector, 2D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMLSL_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMLSL_v_2D.html)     1        -     -     1     u11-14

UMLSL2                                    3          0.25     1        -     -     1     u11-14

 UMLSL2 (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMLSL2_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMLSL2_v_8H.html)     1        -     -     1     u11-14

 UMLSL2 (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMLSL2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMLSL2_v_4S.html)     1        -     -     1     u11-14

 UMLSL2 (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMLSL2_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMLSL2_v_2D.html)     1        -     -     1     u11-14

UMOV                                      ≤10        0.5      1        1     -     1

 UMOV (B to W)                            [≤10](https://dougallj.github.io/applecpu/measurements/firestorm/UMOV_B_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/UMOV_B_to_W.html)      1        1     -     1

 UMOV (H to W)                            [≤10](https://dougallj.github.io/applecpu/measurements/firestorm/UMOV_H_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/UMOV_H_to_W.html)      1        1     -     1

 UMOV (S to W)                            [≤10](https://dougallj.github.io/applecpu/measurements/firestorm/UMOV_S_to_W.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/UMOV_S_to_W.html)      1        1     -     1

 UMOV (D to X)                            [≤10](https://dougallj.github.io/applecpu/measurements/firestorm/UMOV_D_to_X.html)        [0.5](https://dougallj.github.io/applecpu/measurements/firestorm/UMOV_D_to_X.html)      1        1     -     1

UMULL                                     3          0.25     1        -     -     1     u11-14

 UMULL (by element, 4S)                   [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMULL_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMULL_by_el_4S.html)     1        -     -     1     u11-14

 UMULL (by element, 2D)                   [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMULL_by_el_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMULL_by_el_2D.html)     1        -     -     1     u11-14

UMULL2                                    3          0.25     1        -     -     1     u11-14

 UMULL2 (by element, 4S)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMULL2_by_el_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMULL2_by_el_4S.html)     1        -     -     1     u11-14

 UMULL2 (by element, 2D)                  [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMULL2_by_el_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMULL2_by_el_2D.html)     1        -     -     1     u11-14

UMULL                                     3          0.25     1        -     -     1     u11-14

 UMULL (vector, 8H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMULL_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMULL_v_8H.html)     1        -     -     1     u11-14

 UMULL (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMULL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMULL_v_4S.html)     1        -     -     1     u11-14

 UMULL (vector, 2D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMULL_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMULL_v_2D.html)     1        -     -     1     u11-14

UMULL2                                    3          0.25     1        -     -     1     u11-14

 UMULL2 (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMULL2_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMULL2_v_8H.html)     1        -     -     1     u11-14

 UMULL2 (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMULL2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMULL2_v_4S.html)     1        -     -     1     u11-14

 UMULL2 (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UMULL2_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UMULL2_v_2D.html)     1        -     -     1     u11-14

UQADD                                     3          0.25     1        -     -     1     u11-14

 UQADD (scalar, B)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQADD_s_B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQADD_s_B.html)     1        -     -     1     u11-14

 UQADD (scalar, H)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQADD_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQADD_s_H.html)     1        -     -     1     u11-14

 UQADD (scalar, S)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQADD_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQADD_s_S.html)     1        -     -     1     u11-14

 UQADD (scalar, D)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQADD_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQADD_s_D.html)     1        -     -     1     u11-14

 UQADD (vector, 8B)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQADD_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQADD_v_8B.html)     1        -     -     1     u11-14

 UQADD (vector, 16B)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQADD_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQADD_v_16B.html)     1        -     -     1     u11-14

 UQADD (vector, 4H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQADD_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQADD_v_4H.html)     1        -     -     1     u11-14

 UQADD (vector, 8H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQADD_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQADD_v_8H.html)     1        -     -     1     u11-14

 UQADD (vector, 2S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQADD_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQADD_v_2S.html)     1        -     -     1     u11-14

 UQADD (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQADD_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQADD_v_4S.html)     1        -     -     1     u11-14

 UQADD (vector, 2D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQADD_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQADD_v_2D.html)     1        -     -     1     u11-14

UQRSHL                                    3          0.25     1        -     -     1     u11-14

 UQRSHL (scalar, B)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHL_s_B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHL_s_B.html)     1        -     -     1     u11-14

 UQRSHL (scalar, H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHL_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHL_s_H.html)     1        -     -     1     u11-14

 UQRSHL (scalar, S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHL_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHL_s_S.html)     1        -     -     1     u11-14

 UQRSHL (scalar, D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHL_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHL_s_D.html)     1        -     -     1     u11-14

 UQRSHL (vector, 8B)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHL_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHL_v_8B.html)     1        -     -     1     u11-14

 UQRSHL (vector, 16B)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHL_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHL_v_16B.html)     1        -     -     1     u11-14

 UQRSHL (vector, 4H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHL_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHL_v_4H.html)     1        -     -     1     u11-14

 UQRSHL (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHL_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHL_v_8H.html)     1        -     -     1     u11-14

 UQRSHL (vector, 2S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHL_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHL_v_2S.html)     1        -     -     1     u11-14

 UQRSHL (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHL_v_4S.html)     1        -     -     1     u11-14

 UQRSHL (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHL_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHL_v_2D.html)     1        -     -     1     u11-14

UQRSHRN                                   3          0.25     1        -     -     1     u11-14

 UQRSHRN (H)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHRN_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHRN_H.html)     1        -     -     1     u11-14

 UQRSHRN (S)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHRN_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHRN_S.html)     1        -     -     1     u11-14

 UQRSHRN (D)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHRN_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHRN_D.html)     1        -     -     1     u11-14

 UQRSHRN (8H)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHRN_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHRN_8H.html)     1        -     -     1     u11-14

 UQRSHRN (4S)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHRN_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHRN_4S.html)     1        -     -     1     u11-14

 UQRSHRN (2D)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHRN_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHRN_2D.html)     1        -     -     1     u11-14

UQRSHRN2                                  3          0.25     1        -     -     1     u11-14

 UQRSHRN2 (8H)                            [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHRN2_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHRN2_8H.html)     1        -     -     1     u11-14

 UQRSHRN2 (4S)                            [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHRN2_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHRN2_4S.html)     1        -     -     1     u11-14

 UQRSHRN2 (2D)                            [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHRN2_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQRSHRN2_2D.html)     1        -     -     1     u11-14

UQSHL                                     2          0.25     1        -     -     1     u11-14

 UQSHL (immediate, scalar, B)             [2](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_imm_s_B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_imm_s_B.html)     1        -     -     1     u11-14

 UQSHL (immediate, scalar, H)             [2](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_imm_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_imm_s_H.html)     1        -     -     1     u11-14

 UQSHL (immediate, scalar, S)             [2](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_imm_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_imm_s_S.html)     1        -     -     1     u11-14

 UQSHL (immediate, scalar, D)             [2](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_imm_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_imm_s_D.html)     1        -     -     1     u11-14

 UQSHL (immediate, vector, 8B)            [2](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_imm_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_imm_v_8B.html)     1        -     -     1     u11-14

 UQSHL (immediate, vector, 16B)           [2](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_imm_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_imm_v_16B.html)     1        -     -     1     u11-14

 UQSHL (immediate, vector, 4H)            [2](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_imm_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_imm_v_4H.html)     1        -     -     1     u11-14

 UQSHL (immediate, vector, 8H)            [2](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_imm_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_imm_v_8H.html)     1        -     -     1     u11-14

 UQSHL (immediate, vector, 2S)            [2](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_imm_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_imm_v_2S.html)     1        -     -     1     u11-14

 UQSHL (immediate, vector, 4S)            [2](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_imm_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_imm_v_4S.html)     1        -     -     1     u11-14

 UQSHL (immediate, vector, 2D)            [2](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_imm_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_imm_v_2D.html)     1        -     -     1     u11-14

 UQSHL (scalar, B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_s_B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_s_B.html)     1        -     -     1     u11-14

 UQSHL (scalar, H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_s_H.html)     1        -     -     1     u11-14

 UQSHL (scalar, S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_s_S.html)     1        -     -     1     u11-14

 UQSHL (scalar, D)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_s_D.html)     1        -     -     1     u11-14

 UQSHL (vector, 8B)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_v_8B.html)     1        -     -     1     u11-14

 UQSHL (vector, 16B)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_v_16B.html)     1        -     -     1     u11-14

 UQSHL (vector, 4H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_v_4H.html)     1        -     -     1     u11-14

 UQSHL (vector, 8H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_v_8H.html)     1        -     -     1     u11-14

 UQSHL (vector, 2S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_v_2S.html)     1        -     -     1     u11-14

 UQSHL (vector, 4S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_v_4S.html)     1        -     -     1     u11-14

 UQSHL (vector, 2D)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHL_v_2D.html)     1        -     -     1     u11-14

UQSHRN                                    3          0.25     1        -     -     1     u11-14

 UQSHRN (H)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHRN_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHRN_H.html)     1        -     -     1     u11-14

 UQSHRN (S)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHRN_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHRN_S.html)     1        -     -     1     u11-14

 UQSHRN (D)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHRN_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHRN_D.html)     1        -     -     1     u11-14

 UQSHRN (8H)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHRN_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHRN_8H.html)     1        -     -     1     u11-14

 UQSHRN (4S)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHRN_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHRN_4S.html)     1        -     -     1     u11-14

 UQSHRN (2D)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHRN_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHRN_2D.html)     1        -     -     1     u11-14

UQSHRN2                                   3          0.25     1        -     -     1     u11-14

 UQSHRN2 (8H)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHRN2_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHRN2_8H.html)     1        -     -     1     u11-14

 UQSHRN2 (4S)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHRN2_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHRN2_4S.html)     1        -     -     1     u11-14

 UQSHRN2 (2D)                             [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHRN2_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSHRN2_2D.html)     1        -     -     1     u11-14

UQSUB                                     3          0.25     1        -     -     1     u11-14

 UQSUB (scalar, B)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQSUB_s_B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSUB_s_B.html)     1        -     -     1     u11-14

 UQSUB (scalar, H)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQSUB_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSUB_s_H.html)     1        -     -     1     u11-14

 UQSUB (scalar, S)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQSUB_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSUB_s_S.html)     1        -     -     1     u11-14

 UQSUB (scalar, D)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQSUB_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSUB_s_D.html)     1        -     -     1     u11-14

 UQSUB (vector, 8B)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQSUB_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSUB_v_8B.html)     1        -     -     1     u11-14

 UQSUB (vector, 16B)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQSUB_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSUB_v_16B.html)     1        -     -     1     u11-14

 UQSUB (vector, 4H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQSUB_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSUB_v_4H.html)     1        -     -     1     u11-14

 UQSUB (vector, 8H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQSUB_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSUB_v_8H.html)     1        -     -     1     u11-14

 UQSUB (vector, 2S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQSUB_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSUB_v_2S.html)     1        -     -     1     u11-14

 UQSUB (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQSUB_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSUB_v_4S.html)     1        -     -     1     u11-14

 UQSUB (vector, 2D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQSUB_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQSUB_v_2D.html)     1        -     -     1     u11-14

UQXTN                                     3          0.25     1        -     -     1     u11-14

 UQXTN (H)                                [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQXTN_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQXTN_H.html)     1        -     -     1     u11-14

 UQXTN (S)                                [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQXTN_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQXTN_S.html)     1        -     -     1     u11-14

 UQXTN (D)                                [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQXTN_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQXTN_D.html)     1        -     -     1     u11-14

 UQXTN (8H)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQXTN_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQXTN_8H.html)     1        -     -     1     u11-14

 UQXTN (4S)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQXTN_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQXTN_4S.html)     1        -     -     1     u11-14

 UQXTN (2D)                               [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQXTN_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQXTN_2D.html)     1        -     -     1     u11-14

UQXTN2                                    3          0.25     1        -     -     1     u11-14

 UQXTN2 (8H)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQXTN2_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQXTN2_8H.html)     1        -     -     1     u11-14

 UQXTN2 (4S)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQXTN2_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQXTN2_4S.html)     1        -     -     1     u11-14

 UQXTN2 (2D)                              [3](https://dougallj.github.io/applecpu/measurements/firestorm/UQXTN2_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UQXTN2_2D.html)     1        -     -     1     u11-14

URECPE                                    3          1        1        -     -     1     u14

 URECPE (vector, 2S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/URECPE_v_2S.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/URECPE_v_2S.html)        1        -     -     1     u14

 URECPE (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/URECPE_v_4S.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/URECPE_v_4S.html)        1        -     -     1     u14

URHADD                                    2          0.25     1        -     -     1     u11-14

 URHADD (vector, 8B)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/URHADD_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/URHADD_v_8B.html)     1        -     -     1     u11-14

 URHADD (vector, 16B)                     [2](https://dougallj.github.io/applecpu/measurements/firestorm/URHADD_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/URHADD_v_16B.html)     1        -     -     1     u11-14

 URHADD (vector, 4H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/URHADD_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/URHADD_v_4H.html)     1        -     -     1     u11-14

 URHADD (vector, 8H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/URHADD_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/URHADD_v_8H.html)     1        -     -     1     u11-14

 URHADD (vector, 2S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/URHADD_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/URHADD_v_2S.html)     1        -     -     1     u11-14

 URHADD (vector, 4S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/URHADD_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/URHADD_v_4S.html)     1        -     -     1     u11-14

URSHL                                     3          0.25     1        -     -     1     u11-14

 URSHL (vector, 8B)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/URSHL_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/URSHL_v_8B.html)     1        -     -     1     u11-14

 URSHL (vector, 16B)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/URSHL_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/URSHL_v_16B.html)     1        -     -     1     u11-14

 URSHL (vector, 4H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/URSHL_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/URSHL_v_4H.html)     1        -     -     1     u11-14

 URSHL (vector, 8H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/URSHL_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/URSHL_v_8H.html)     1        -     -     1     u11-14

 URSHL (vector, 2S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/URSHL_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/URSHL_v_2S.html)     1        -     -     1     u11-14

 URSHL (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/URSHL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/URSHL_v_4S.html)     1        -     -     1     u11-14

 URSHL (vector, 2D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/URSHL_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/URSHL_v_2D.html)     1        -     -     1     u11-14

 URSHL (vector, D)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/URSHL_v_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/URSHL_v_D.html)     1        -     -     1     u11-14

URSHR                                     3          0.25     1        -     -     1     u11-14

 URSHR (vector, 8B)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/URSHR_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/URSHR_v_8B.html)     1        -     -     1     u11-14

 URSHR (vector, 16B)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/URSHR_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/URSHR_v_16B.html)     1        -     -     1     u11-14

 URSHR (vector, 4H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/URSHR_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/URSHR_v_4H.html)     1        -     -     1     u11-14

 URSHR (vector, 8H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/URSHR_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/URSHR_v_8H.html)     1        -     -     1     u11-14

 URSHR (vector, 2S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/URSHR_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/URSHR_v_2S.html)     1        -     -     1     u11-14

 URSHR (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/URSHR_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/URSHR_v_4S.html)     1        -     -     1     u11-14

 URSHR (vector, 2D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/URSHR_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/URSHR_v_2D.html)     1        -     -     1     u11-14

 URSHR (vector, D)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/URSHR_v_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/URSHR_v_D.html)     1        -     -     1     u11-14

URSQRTE                                   3          1        1        -     -     1     u14

 URSQRTE (vector, 2S)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/URSQRTE_v_2S.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/URSQRTE_v_2S.html)        1        -     -     1     u14

 URSQRTE (vector, 4S)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/URSQRTE_v_4S.html)          [1](https://dougallj.github.io/applecpu/measurements/firestorm/URSQRTE_v_4S.html)        1        -     -     1     u14

URSRA                                     3          0.25     1        -     -     1     u11-14

 URSRA (vector, 8B)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/URSRA_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/URSRA_v_8B.html)     1        -     -     1     u11-14

 URSRA (vector, 16B)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/URSRA_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/URSRA_v_16B.html)     1        -     -     1     u11-14

 URSRA (vector, 4H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/URSRA_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/URSRA_v_4H.html)     1        -     -     1     u11-14

 URSRA (vector, 8H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/URSRA_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/URSRA_v_8H.html)     1        -     -     1     u11-14

 URSRA (vector, 2S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/URSRA_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/URSRA_v_2S.html)     1        -     -     1     u11-14

 URSRA (vector, 4S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/URSRA_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/URSRA_v_4S.html)     1        -     -     1     u11-14

 URSRA (vector, 2D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/URSRA_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/URSRA_v_2D.html)     1        -     -     1     u11-14

 URSRA (vector, D)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/URSRA_v_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/URSRA_v_D.html)     1        -     -     1     u11-14

USHL                                      2          0.25     1        -     -     1     u11-14

 USHL (vector, 8B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/USHL_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USHL_v_8B.html)     1        -     -     1     u11-14

 USHL (vector, 16B)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/USHL_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USHL_v_16B.html)     1        -     -     1     u11-14

 USHL (vector, 4H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/USHL_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USHL_v_4H.html)     1        -     -     1     u11-14

 USHL (vector, 8H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/USHL_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USHL_v_8H.html)     1        -     -     1     u11-14

 USHL (vector, 2S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/USHL_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USHL_v_2S.html)     1        -     -     1     u11-14

 USHL (vector, 4S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/USHL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USHL_v_4S.html)     1        -     -     1     u11-14

 USHL (vector, 2D)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/USHL_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USHL_v_2D.html)     1        -     -     1     u11-14

 USHL (vector, D)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/USHL_v_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USHL_v_D.html)     1        -     -     1     u11-14

USHLL                                     2          0.25     1        -     -     1     u11-14

 USHLL (8H)                               [2](https://dougallj.github.io/applecpu/measurements/firestorm/USHLL_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USHLL_8H.html)     1        -     -     1     u11-14

 USHLL (4S)                               [2](https://dougallj.github.io/applecpu/measurements/firestorm/USHLL_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USHLL_4S.html)     1        -     -     1     u11-14

 USHLL (2D)                               [2](https://dougallj.github.io/applecpu/measurements/firestorm/USHLL_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USHLL_2D.html)     1        -     -     1     u11-14

USHLL2                                    2          0.25     1        -     -     1     u11-14

 USHLL2 (8H)                              [2](https://dougallj.github.io/applecpu/measurements/firestorm/USHLL2_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USHLL2_8H.html)     1        -     -     1     u11-14

 USHLL2 (4S)                              [2](https://dougallj.github.io/applecpu/measurements/firestorm/USHLL2_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USHLL2_4S.html)     1        -     -     1     u11-14

 USHLL2 (2D)                              [2](https://dougallj.github.io/applecpu/measurements/firestorm/USHLL2_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USHLL2_2D.html)     1        -     -     1     u11-14

USHR                                      2          0.25     1        -     -     1     u11-14

 USHR (vector, 8B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/USHR_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USHR_v_8B.html)     1        -     -     1     u11-14

 USHR (vector, 16B)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/USHR_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USHR_v_16B.html)     1        -     -     1     u11-14

 USHR (vector, 4H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/USHR_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USHR_v_4H.html)     1        -     -     1     u11-14

 USHR (vector, 8H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/USHR_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USHR_v_8H.html)     1        -     -     1     u11-14

 USHR (vector, 2S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/USHR_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USHR_v_2S.html)     1        -     -     1     u11-14

 USHR (vector, 4S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/USHR_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USHR_v_4S.html)     1        -     -     1     u11-14

 USHR (vector, 2D)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/USHR_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USHR_v_2D.html)     1        -     -     1     u11-14

 USHR (vector, D)                         [2](https://dougallj.github.io/applecpu/measurements/firestorm/USHR_v_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USHR_v_D.html)     1        -     -     1     u11-14

USQADD                                    3          0.25     1        -     -     1     u11-14

 USQADD (scalar, B)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/USQADD_s_B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USQADD_s_B.html)     1        -     -     1     u11-14

 USQADD (scalar, H)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/USQADD_s_H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USQADD_s_H.html)     1        -     -     1     u11-14

 USQADD (scalar, S)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/USQADD_s_S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USQADD_s_S.html)     1        -     -     1     u11-14

 USQADD (scalar, D)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/USQADD_s_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USQADD_s_D.html)     1        -     -     1     u11-14

 USQADD (vector, 8B)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/USQADD_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USQADD_v_8B.html)     1        -     -     1     u11-14

 USQADD (vector, 16B)                     [3](https://dougallj.github.io/applecpu/measurements/firestorm/USQADD_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USQADD_v_16B.html)     1        -     -     1     u11-14

 USQADD (vector, 4H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/USQADD_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USQADD_v_4H.html)     1        -     -     1     u11-14

 USQADD (vector, 8H)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/USQADD_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USQADD_v_8H.html)     1        -     -     1     u11-14

 USQADD (vector, 2S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/USQADD_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USQADD_v_2S.html)     1        -     -     1     u11-14

 USQADD (vector, 4S)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/USQADD_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USQADD_v_4S.html)     1        -     -     1     u11-14

 USQADD (vector, 2D)                      [3](https://dougallj.github.io/applecpu/measurements/firestorm/USQADD_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USQADD_v_2D.html)     1        -     -     1     u11-14

USRA                                      3          0.25     1        -     -     1     u11-14

 USRA (vector, 8B)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/USRA_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USRA_v_8B.html)     1        -     -     1     u11-14

 USRA (vector, 16B)                       [3](https://dougallj.github.io/applecpu/measurements/firestorm/USRA_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USRA_v_16B.html)     1        -     -     1     u11-14

 USRA (vector, 4H)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/USRA_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USRA_v_4H.html)     1        -     -     1     u11-14

 USRA (vector, 8H)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/USRA_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USRA_v_8H.html)     1        -     -     1     u11-14

 USRA (vector, 2S)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/USRA_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USRA_v_2S.html)     1        -     -     1     u11-14

 USRA (vector, 4S)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/USRA_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USRA_v_4S.html)     1        -     -     1     u11-14

 USRA (vector, 2D)                        [3](https://dougallj.github.io/applecpu/measurements/firestorm/USRA_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USRA_v_2D.html)     1        -     -     1     u11-14

 USRA (vector, D)                         [3](https://dougallj.github.io/applecpu/measurements/firestorm/USRA_v_D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USRA_v_D.html)     1        -     -     1     u11-14

USUBL                                     2          0.25     1        -     -     1     u11-14

 USUBL (vector, 8H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/USUBL_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USUBL_v_8H.html)     1        -     -     1     u11-14

 USUBL (vector, 4S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/USUBL_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USUBL_v_4S.html)     1        -     -     1     u11-14

 USUBL (vector, 2D)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/USUBL_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USUBL_v_2D.html)     1        -     -     1     u11-14

USUBL2                                    2          0.25     1        -     -     1     u11-14

 USUBL2 (vector, 8H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/USUBL2_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USUBL2_v_8H.html)     1        -     -     1     u11-14

 USUBL2 (vector, 4S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/USUBL2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USUBL2_v_4S.html)     1        -     -     1     u11-14

 USUBL2 (vector, 2D)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/USUBL2_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USUBL2_v_2D.html)     1        -     -     1     u11-14

USUBW                                     2          0.25     1        -     -     1     u11-14

 USUBW (vector, 8H)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/USUBW_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USUBW_v_8H.html)     1        -     -     1     u11-14

 USUBW (vector, 4S)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/USUBW_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USUBW_v_4S.html)     1        -     -     1     u11-14

 USUBW (vector, 2D)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/USUBW_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USUBW_v_2D.html)     1        -     -     1     u11-14

USUBW2                                    2          0.25     1        -     -     1     u11-14

 USUBW2 (vector, 8H)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/USUBW2_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USUBW2_v_8H.html)     1        -     -     1     u11-14

 USUBW2 (vector, 4S)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/USUBW2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USUBW2_v_4S.html)     1        -     -     1     u11-14

 USUBW2 (vector, 2D)                      [2](https://dougallj.github.io/applecpu/measurements/firestorm/USUBW2_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/USUBW2_v_2D.html)     1        -     -     1     u11-14

UXTL                                      2          0.25     1        -     -     1     u11-14

 UXTL (8H)                                [2](https://dougallj.github.io/applecpu/measurements/firestorm/UXTL_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UXTL_8H.html)     1        -     -     1     u11-14

 UXTL (4S)                                [2](https://dougallj.github.io/applecpu/measurements/firestorm/UXTL_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UXTL_4S.html)     1        -     -     1     u11-14

 UXTL (2D)                                [2](https://dougallj.github.io/applecpu/measurements/firestorm/UXTL_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UXTL_2D.html)     1        -     -     1     u11-14

UXTL2                                     2          0.25     1        -     -     1     u11-14

 UXTL2 (8H)                               [2](https://dougallj.github.io/applecpu/measurements/firestorm/UXTL2_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UXTL2_8H.html)     1        -     -     1     u11-14

 UXTL2 (4S)                               [2](https://dougallj.github.io/applecpu/measurements/firestorm/UXTL2_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UXTL2_4S.html)     1        -     -     1     u11-14

 UXTL2 (2D)                               [2](https://dougallj.github.io/applecpu/measurements/firestorm/UXTL2_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UXTL2_2D.html)     1        -     -     1     u11-14

UZP1                                      2          0.25     1        -     -     1     u11-14

 UZP1 (vector, 8B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/UZP1_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UZP1_v_8B.html)     1        -     -     1     u11-14

 UZP1 (vector, 16B)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UZP1_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UZP1_v_16B.html)     1        -     -     1     u11-14

 UZP1 (vector, 4H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/UZP1_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UZP1_v_4H.html)     1        -     -     1     u11-14

 UZP1 (vector, 8H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/UZP1_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UZP1_v_8H.html)     1        -     -     1     u11-14

 UZP1 (vector, 2S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/UZP1_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UZP1_v_2S.html)     1        -     -     1     u11-14

 UZP1 (vector, 4S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/UZP1_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UZP1_v_4S.html)     1        -     -     1     u11-14

 UZP1 (vector, 2D)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/UZP1_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UZP1_v_2D.html)     1        -     -     1     u11-14

UZP2                                      2          0.25     1        -     -     1     u11-14

 UZP2 (vector, 8B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/UZP2_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UZP2_v_8B.html)     1        -     -     1     u11-14

 UZP2 (vector, 16B)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/UZP2_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UZP2_v_16B.html)     1        -     -     1     u11-14

 UZP2 (vector, 4H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/UZP2_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UZP2_v_4H.html)     1        -     -     1     u11-14

 UZP2 (vector, 8H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/UZP2_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UZP2_v_8H.html)     1        -     -     1     u11-14

 UZP2 (vector, 2S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/UZP2_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UZP2_v_2S.html)     1        -     -     1     u11-14

 UZP2 (vector, 4S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/UZP2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UZP2_v_4S.html)     1        -     -     1     u11-14

 UZP2 (vector, 2D)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/UZP2_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/UZP2_v_2D.html)     1        -     -     1     u11-14

XAR                                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/XAR.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/XAR.html)     1        -     -     1     u11-14

XTN                                       2          0.25     1        -     -     1     u11-14

 XTN (8H)                                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/XTN_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/XTN_8H.html)     1        -     -     1     u11-14

 XTN (4S)                                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/XTN_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/XTN_4S.html)     1        -     -     1     u11-14

 XTN (2D)                                 [2](https://dougallj.github.io/applecpu/measurements/firestorm/XTN_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/XTN_2D.html)     1        -     -     1     u11-14

XTN2                                      2          0.25     1        -     -     1     u11-14

 XTN2 (8H)                                [2](https://dougallj.github.io/applecpu/measurements/firestorm/XTN2_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/XTN2_8H.html)     1        -     -     1     u11-14

 XTN2 (4S)                                [2](https://dougallj.github.io/applecpu/measurements/firestorm/XTN2_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/XTN2_4S.html)     1        -     -     1     u11-14

 XTN2 (2D)                                [2](https://dougallj.github.io/applecpu/measurements/firestorm/XTN2_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/XTN2_2D.html)     1        -     -     1     u11-14

ZIP1                                      2          0.25     1        -     -     1     u11-14

 ZIP1 (vector, 8B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/ZIP1_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ZIP1_v_8B.html)     1        -     -     1     u11-14

 ZIP1 (vector, 16B)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/ZIP1_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ZIP1_v_16B.html)     1        -     -     1     u11-14

 ZIP1 (vector, 4H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/ZIP1_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ZIP1_v_4H.html)     1        -     -     1     u11-14

 ZIP1 (vector, 8H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/ZIP1_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ZIP1_v_8H.html)     1        -     -     1     u11-14

 ZIP1 (vector, 2S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/ZIP1_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ZIP1_v_2S.html)     1        -     -     1     u11-14

 ZIP1 (vector, 4S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/ZIP1_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ZIP1_v_4S.html)     1        -     -     1     u11-14

 ZIP1 (vector, 2D)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/ZIP1_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ZIP1_v_2D.html)     1        -     -     1     u11-14

ZIP2                                      2          0.25     1        -     -     1     u11-14

 ZIP2 (vector, 8B)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/ZIP2_v_8B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ZIP2_v_8B.html)     1        -     -     1     u11-14

 ZIP2 (vector, 16B)                       [2](https://dougallj.github.io/applecpu/measurements/firestorm/ZIP2_v_16B.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ZIP2_v_16B.html)     1        -     -     1     u11-14

 ZIP2 (vector, 4H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/ZIP2_v_4H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ZIP2_v_4H.html)     1        -     -     1     u11-14

 ZIP2 (vector, 8H)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/ZIP2_v_8H.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ZIP2_v_8H.html)     1        -     -     1     u11-14

 ZIP2 (vector, 2S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/ZIP2_v_2S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ZIP2_v_2S.html)     1        -     -     1     u11-14

 ZIP2 (vector, 4S)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/ZIP2_v_4S.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ZIP2_v_4S.html)     1        -     -     1     u11-14

 ZIP2 (vector, 2D)                        [2](https://dougallj.github.io/applecpu/measurements/firestorm/ZIP2_v_2D.html)          [0.25](https://dougallj.github.io/applecpu/measurements/firestorm/ZIP2_v_2D.html)     1        -     -     1     u11-14
