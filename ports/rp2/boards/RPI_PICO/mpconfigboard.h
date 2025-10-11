// Board and hardware specific configuration
#define MICROPY_HW_BOARD_NAME                   "Vicharak Shrike FPGA"
#define MICROPY_HW_FLASH_STORAGE_BYTES          (1408 * 1024)
#define MICROPY_HW_USB_MSC_INQUIRY_VENDOR_STRING   "Vicharak"
#define MICROPY_HW_USB_MSC_INQUIRY_PRODUCT_STRING  "Shrike"
#define MICROPY_HW_USB_MSC_INQUIRY_REVISION_STRING "1.0"


// enable usb serial (CDC)
#define MICROPY_HW_USB_CDC (1)

// enable usb mass storage (MSC) — this makes /flash available as a USB drive
#define MICROPY_HW_USB_MSC (1)

#define MICROPY_HW_USB_MSC_VOLUME_LABEL "Shrike"
#ifndef MICROPY_HW_USB_SERIAL_NUMBER_STRING  
#define MICROPY_HW_USB_SERIAL_NUMBER_STRING "Shrike"
#endif
