package internal

import (
	"fmt"

	"github.com/skip2/go-qrcode"
)

func GenQr(link string) error { // returns image/file
	var png []byte
	png, err := qrcode.Encode(link, qrcode.Medium, 256)

	if err != nil {
		return err
	}

	fmt.Println(png) // just to slince error
	return nil
}

//serve to python
