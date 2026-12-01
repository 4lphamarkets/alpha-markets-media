"""Alias v31: ahora son 7 portadas -> portadas7.py"""
import runpy,sys,pathlib
runpy.run_path(str(pathlib.Path(__file__).with_name("portadas7.py")),run_name="__main__")
