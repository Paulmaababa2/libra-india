import sys,os,docbuilder
b=docbuilder.CDocBuilder();b.OpenFile(os.path.abspath(sys.argv[1]),"");b.SaveFile("pdf",os.path.abspath(sys.argv[2]));b.CloseFile()
