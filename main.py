import os #modul untuk bekerja dengan file manager/explorer
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QVBoxLayout,
                             QHBoxLayout, QPushButton, QListWidget, QFileDialog)
#QFileDialog untuk mengambil file di folder nantinya

from PyQt5.QtCore import Qt #untuk menjaga rasio gambar
from PyQt5.QtGui import QPixmap #mengatur layar

from PIL import Image #editing gambar
from PIL.ImageFilter import *
from PIL import * #ambil smua funct yg ada di modul PIL

app = QApplication([]) #membuat aplikasi
window = QWidget() #membuat window aplikasi
window.resize(700, 500) #mengatur ukuran window
window.setWindowTitle('Easy Editor') #membuat judul aplikasi

#membuat button" yang dibutuhkan
btn_folder = QPushButton('Folder')
btn_left = QPushButton('Left')
btn_right = QPushButton('Right')
btn_mirror = QPushButton('Mirror')
btn_sharp = QPushButton('Sharp')
btn_bw = QPushButton('B&W')

lbl_img = QLabel('Image')

lw_file = QListWidget()

main_layout = QHBoxLayout()
layout_kiri = QVBoxLayout()
layout_kanan = QVBoxLayout()
layout_tombol = QHBoxLayout()

layout_kiri.addWidget(btn_folder)
layout_kiri.addWidget(lw_file)

layout_tombol.addWidget(btn_left)
layout_tombol.addWidget(btn_right)
layout_tombol.addWidget(btn_mirror)
layout_tombol.addWidget(btn_sharp)
layout_tombol.addWidget(btn_bw)

layout_kanan.addWidget(lbl_img, 95) #label gambar sebesar tinggi 95%
layout_kanan.addLayout(layout_tombol, 5) #layout tombol tinggi hanya 5%

main_layout.addLayout(layout_kiri, 20) #layout kiri hanya memiliki lebar 20%
main_layout.addLayout(layout_kanan, 80) #layout kanan hanya memiliki lebar 80%
window.setLayout(main_layout) #memunculkan layout kita
window.show() #menampilkan window

workfolder = '' #menyimpan posisi folder dari editing gambarnya


def filter(files, extension): #function yang digunakan untuk memfilter file yang ingin ditampilkan
   results = [] #menampung hasil file" yang extensionnya sesuai
   for filename in files: #mengambil seluruh file satu per satu
      for ext in extension: #mengambil data extension satu per satu
         if filename.endswith(ext): #cek apakah bagian akhir file sudah cocok dengan extension yang dicari
            results.append(filename) #memasukkan file tersebut ke results
   return results #mengambilkan hasil data dari proses filter extension

def chooseFolder(): #function untuk memilih folder yang akan digunakan
   global workfolder #variabel menyimpan folder yang akan kita proses
   workfolder = QFileDialog.getExistingDirectory() #membuka file explorer dan memilih folder yang ingin kita proses

def showFileNameList():
   extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp'] #jenis extension yang boleh digunakan
   chooseFolder() #memanggil function choosefolder untuk memilih folder
   filenames = filter(os.listdir(workfolder), extensions) #mengambil file" untuk ditampilkan di aplikasi
   lw_file.clear() #mengclear data" di list
   for filename in filenames: #mengambil file dari list satu persatu
      lw_file.addItem(filename) #menambahkan item ke list file

#class untuk supaya kita bisa membuat kode editing gambar
class ImageProcessor():
   def __init__(self):
       self.image = None #menyimpan object gambar
       self.dir = None #menyimpan object directory atau folder
       self.filename = None #menyimpan nama file object gambar
       self.save_dir = "Modified/" #membuat alamat folder baru untuk menyimpan gambar yang sudah di edit

   def loadImage(self, dir, filename): #method untuk mengload atau mengambil gambar
      self.dir = dir #menyimpan data dir
      self.filename = filename #menyimpan data filename
      image_path = os.path.join(dir, filename) #membuat alamat untuk mengambil data gambar
      self.image = Image.open(image_path) #membuka gambar dan menyimpannya di self image

   def showImage(self, path): #method untuk memunculkan gambar ke layar
      lbl_img.hide() #menyembunyikan tulisan
      pixmapimage = QPixmap(path) #mengambil data gambar dan disimpan ke variabel
      #mengambil lebar dan tinggi tulisan label image untuk diberikan ke gambar yang ingin dimunculkan
      w, h = lbl_img.width(), lbl_img.height()
      #mengatur ulang lebar dan tinggi gambar serta rationya jangan sampe gepeng/rusak
      pixmapimage = pixmapimage.scaled(w, h, Qt.KeepAspectRatio)
      lbl_img.setPixmap(pixmapimage) #menaruh gambar di label image
      lbl_img.show() #gambar dimunculkan

   def saveImage(self): #method utk menyimpan hasil gambar
      path = os.path.join(workfolder, self.save_dir) #membuat file ke sub folder modified / save dir
      if not(os.path.exists(path) or os.path.isdir(path)): #cek apakah ada sub folder modified di folder tsb
         os.mkdir(path) #jika tdk ad kt buatkan sub folderny
      fullname = os.path.join(path, self.filename) #menjoinkan alamat folder + nama filenya
      self.image.save(fullname) #menyimpan file image

   def do_left(self): #method untuk editing putar ke kiri
      self.image = self.image.transpose(Image.ROTATE_90) #memutar gambar 90 derajat
      self.saveImage() #menyimpan hasil editing gambar
      image_path = os.path.join(workfolder, self.save_dir, self.filename) #mengambil path untuk load gambar
      workimage.showImage(image_path)

   def do_right(self): #method untuk editing putar ke kanan
      self.image = self.image.transpose(Image.ROTATE_270) #memutar gambar 270 derajat
      self.saveImage() #menyimpan hasil editing gambar
      image_path = os.path.join(workfolder, self.save_dir, self.filename) #mengambil path untuk load gambar
      workimage.showImage(image_path)

   def do_mirror(self): #method untuk editing mirror
      self.image = self.image.transpose(Image.FLIP_LEFT_RIGHT) 
      self.saveImage() #menyimpan hasil editing gambar
      image_path = os.path.join(workfolder, self.save_dir, self.filename) #mengambil path untuk load gambar
      workimage.showImage(image_path)

   def do_sharpen(self): #method untuk editing kontras
      self.image = self.image.filter(SHARPEN) 
      self.saveImage() #menyimpan hasil editing gambar
      image_path = os.path.join(workfolder, self.save_dir, self.filename) #mengambil path untuk load gambar
      workimage.showImage(image_path)

   def do_bw(self): #method untuk editing bw
      self.image = self.image.convert('L') 
      self.saveImage() #menyimpan hasil editing gambar
      image_path = os.path.join(workfolder, self.save_dir, self.filename) #mengambil path untuk load gambar
      workimage.showImage(image_path)

def showChosenImage():
      if lw_file.currentRow() >- 0: #memastikan ada yang dipilih atau di klik filenya
         filename = lw_file.currentItem().text() #mengambil tulisan dari nama file yang kita klik
         workimage.loadImage(workfolder, filename) #mengload gambar
         image_path = os.path.join(workimage.dir, workimage.filename) #membuat path atau alamat mengambil gambar
         workimage.showImage(image_path) #memunculkan gambar


workimage = ImageProcessor() #membuat object class

#connect objek di layar dengan kode code
lw_file.currentRowChanged.connect(showChosenImage)
btn_folder.clicked.connect(showFileNameList)
btn_left.clicked.connect(workimage.do_left)
btn_right.clicked.connect(workimage.do_right)
btn_mirror.clicked.connect(workimage.do_mirror)
btn_sharp.clicked.connect(workimage.do_sharpen)
btn_bw.clicked.connect(workimage.do_bw)

app.exec_()