// Board and hardware specific configuration
#define MICROPY_HW_BOARD_NAME                   "Vicharak Shrike FPGA"
#define MICROPY_HW_FLASH_STORAGE_BYTES          (1408 * 1024)


// enable usb serial (CDC)
#define MICROPY_HW_USB_CDC (1)

// enable usb mass storage (MSC) — this makes /flash available as a USB drive
#define MICROPY_HW_USB_MSC (1)
