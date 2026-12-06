package internal

import "github.com/skip2/go-qrcode"

func GenQr(link string) (image string, err error) { // returns image/file
	var png []byte
	png, err := qrcode.Encode(link, qrcode.Medium, 256)
	if err != nil {
		return "", err
	}

}

//cound have lan.go pass in a specific not tracking but magic link? thats on lan.go but would also alow multiple devices
