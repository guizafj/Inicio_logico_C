*This project has been created as part of the 42 curriculum by fradiaz.*

## Descripción

**Born2beRoot** consiste en diseñar, endurecer y auditar una máquina virtual Linux siguiendo reglas estrictas de administración de sistemas, seguridad y monitorización, incluyendo la parte obligatoria y el bloque de bonus (particionamiento avanzado, WordPress con `lighttpd` + MariaDB sobre HTTPS y OpenLiteSpeed como servicio de libre elección).

El objetivo del proyecto es demostrar dominio práctico sobre particionamiento cifrado, control de accesos, políticas de contraseñas, auditoría de privilegios, automatización con `cron` y despliegue de servicios web seguros.

<details>
<summary>🇪🇸 Continuar en Español</summary>

### Elección de sistema operativo y desviación de entorno

- **Sistema elegido**: **Debian 13** (`6.12.122+deb13-amd64`), sin entorno gráfico por defecto en el arranque.
  - _Ventajas_: estabilidad contrastada, documentación extensa, ecosistema `APT` maduro y menor sobrecarga frente a entornos de escritorio.
  - _Desventajas_: paquetes de espacio de usuario menos recientes que en ramas _rolling_ y curva inicial de endurecimiento manual (PAM, `sudoers`, TLS).
- **Hipervisor y desviación**: Se utiliza **QEMU/KVM** (`qemu:///session`, `virt-manager`) en lugar de VirtualBox por compatibilidad en el equipo anfitrión, con reenvío de puertos en `127.0.0.1`:
  - `4243 -> 4242` (SSH)
  - `8080 -> 80` (`lighttpd` / WordPress HTTPS)
  - `7080 -> 7080` (OpenLiteSpeed WebAdmin HTTPS)
  - `8088 -> 8088` (OpenLiteSpeed listener)
  - Imagen de disco para cotejar `signature.txt`: `/home/fradiaz/sgoinfre/born2beroot/born2beroot.qcow2`.

### Decisiones principales de diseño

- **Particionado**: Disco `vda` (20G) con `vda1` (`/boot`, 487M) y `vda5` cifrado con LUKS (`vda5_crypt`) sobre `LVMGroup` con volúmenes lógicos separados para `root`, `swap`, `home`, `srv`, `tmp`, `var` y `var--log`.
- **Políticas de seguridad**:
  - `PermitRootLogin no` en SSH (escuchando únicamente en el puerto `4242`).
  - `UFW` activo con reglas TCP explícitas para `4242`, `80`, `7080` y `8088`.
  - `pam_pwquality` y caducidad de contraseñas (`2 / 30 / 7` días).
  - `sudoers` endurecido en `/etc/sudoers.d/sudo_config` (`0440`, `passwd_tries=3`, `requiretty`, mensaje personalizado de error y registro completo de entradas/salidas en `/var/log/sudo/`).
  - AppArmor en modo _enforce_ y `systemd-ssh-generator` enmascarado en `/etc/systemd/system-generators/`.
- **Gestión de usuarios**: Usuario principal `fradiaz` perteneciente a los grupos `sudo` y `user42`.
- **Servicios instalados**:
  - _Obligatorio_: `openssh-server`, `ufw`, `sudo`, `cron`, `apparmor` y el script `/usr/local/bin/monitoring.sh` (`root:root`, `755`).
  - _Bonus_: particionamiento LUKS+LVM (2 pts), WordPress con `lighttpd` + PHP 8.4 CGI (`pcre.jit=0`) + MariaDB sobre HTTPS TLSv1.3/HTTP/2 con certificado SAN en `/etc/ssl/born2beroot/` (2 pts), y **OpenLiteSpeed** como servicio de libre elección con WebAdmin en `7080` y listener en `8088` (1 pt; Apache2 y NGINX excluidos).

### Documentación de `monitoring.sh`

El script `/usr/local/bin/monitoring.sh` (`root:root`, `755`) se ejecuta mediante el `crontab` de `root` en `@reboot` y cada 10 minutos (`*/10`). Calcula cada métrica en una sola pasada, escribe el resultado de forma atómica en `/var/log/monitoring_last.txt` (`root:fradiaz`, `0640`) para lectura post-login en `~/.bash_profile` sin requerir `NOPASSWD`, y emite el mensaje por `wall`.

| Métrica | Comando base | Qué mide |
| :--- | :--- | :--- |
| `Architecture` | `uname -a` | Kernel, arquitectura y distribución. |
| `CPU physical` / `vCPU` | `awk` en `/proc/cpuinfo` y `nproc` | Sockets físicos (con fallback a `1`) y procesadores lógicos. |
| `Memory Usage` | `free --mega` + `awk` | RAM usada, total (MB) y porcentaje en una sola lectura. |
| `Disk Usage` | `df -m -x tmpfs -x devtmpfs -x overlay` | Espacio usado (MB), total (`Gb`) y porcentaje excluyendo `/boot`. |
| `CPU load` | `vmstat 1 2` + `awk` | `100 - idle` de la segunda muestra (intervalo de 1 s). |
| `Last boot` | `who -b` | Fecha y hora del último arranque del sistema. |
| `LVM use` | `lsblk -n -o TYPE` | Comprueba si existe algún volumen de tipo `lvm`. |
| `Connections TCP` | `ss -tan state established` | Total de conexiones TCP activas en estado `ESTABLISHED`. |
| `User log` | `who \| wc -l` | Número de sesiones de usuario iniciadas. |
| `Network` | `hostname -I` y `ip -o link show` | Primera IP activa y dirección MAC (`link/ether`). |
| `Sudo` | `journalctl _COMM=sudo` | Recuento de comandos ejecutados con `sudo` (`COMMAND=`). |

### Comparativas técnicas

| **Comparativa** | **Opción A** | **Opción B** | **Criterio en este proyecto** |
| :--- | :--- | :--- | :--- |
| **SO base** | **Debian** (`apt`, perfiles AppArmor) | **Rocky Linux** (`dnf`, políticas SELinux) | Debian por estabilidad y familiaridad con el ecosistema `APT`. |
| **Control MAC** | **AppArmor** (basado en rutas y perfiles) | **SELinux** (basado en contextos/etiquetas) | AppArmor activo por defecto en el kernel de Debian. |
| **Cortafuegos** | **UFW** (frontend sencillo sobre `netfilter`/`iptables`) | **firewalld** (zonas dinámicas y D-Bus) | `UFW` por simplicidad de reglas TCP explícitas. |
| **Virtualización** | **VirtualBox** (clásico en _subjects_ 42) | **UTM** (QEMU en macOS) / **QEMU/KVM** | QEMU/KVM (`qemu:///session`) por compatibilidad del host. |

### Instrucciones

1. **Firma (`signature.txt`)**: En la raíz del repositorio, se calcula el SHA-256 de la imagen final congelada:
   ```bash
   sha256sum /home/fradiaz/sgoinfre/born2beroot/born2beroot.qcow2 > signature.txt
   sha256sum -c signature.txt
2. **Arranque y acceso**: Inicia el dominio en `virt-manager` / `virsh`, desbloquea `vda5_crypt`, inicia sesión con `fradiaz` y conecta por SSH en `localhost:4243` (reenviado a `4242`).

### Comandos de verificación

```bash
# 1. Preliminares y firma
ls -la signature.txt
sha256sum /home/fradiaz/sgoinfre/born2beroot/born2beroot.qcow2
diff -u <(awk '{print $1}' signature.txt) <(sha256sum /home/fradiaz/sgoinfre/born2beroot/born2beroot.qcow2 | awk '{print $1}')
```

```bash
# 2. Arranque simple, SO, UFW y SSH
uname -a
uname --kernel-version
cat /etc/os-release
ls /usr/bin/*session
sudo ufw status
sudo service ufw status
sudo service ssh status
```

```bash
# 3. Usuarios, grupos y política de contraseñas
id fradiaz
getent group sudo user42
sudo adduser <nuevo_usuario>
sudo addgroup <nuevo_grupo>
sudo adduser <nuevo_usuario> <nuevo_grupo>
id <nuevo_usuario>
sudo chage -l root fradiaz <nuevo_usuario>
```

```bash
# 4. Hostname y particiones (LVM + LUKS)
hostname
cat /etc/hostname
sudo nano /etc/hostname
cat /etc/hostname
# Temporary hostname test & restore after reboot:
# sudo hostnamectl set-hostname <login>42 && sudo reboot
# sudo hostnamectl set-hostname fradiaz42 && sudo reboot
lsblk -f
df -hT
```

```bash
# 5. Sudo y registros de auditoría
which sudo
sudo adduser <nuevo_usuario> sudo
getent group sudo
sudo visudo -c
sudo cat /etc/sudoers.d/sudo_config
sudo ls -la /var/log/sudo/
sudo cat /var/log/sudo/sudo_config
```

```bash
# 6. UFW (incluyendo alta y borrado temporal de 8080)
which ufw
dpkg -s ufw
sudo ufw status numbered
sudo ufw allow 8080/tcp
sudo ufw status numbered
sudo ufw delete <num_regla>
sudo ufw status numbered
```

```bash
# 7. SSH (puerto 4242 y bloqueo de root)
sudo ss -tlnp | grep 4242
which ssh
ssh -p 4243 fradiaz@127.0.0.1
ssh -p 4243 root@127.0.0.1
```

```bash
# 8. Monitorización y cron (1 min y desactivación al inicio sin editar el script)
cat /usr/local/bin/monitoring.sh
ls -la /usr/local/bin/monitoring.sh
sudo crontab -l
sudo crontab -u root -e
sudo journalctl -u cron -b --no-pager | grep monitoring.sh
```

```bash
# 9. Bonus: WordPress (lighttpd + MariaDB + HTTPS) y OpenLiteSpeed
curl -vkI https://127.0.0.1:8080/
curl -vkI https://127.0.0.1:7080/
curl -i http://127.0.0.1:8088/
```

## Recursos

- Documentación oficial de Debian (`debian.org/doc`), `man 5 sudoers`, `man 8 ufw`, `man 8 cryptsetup`, `man 8 lvm`, `man 5 crontab` y documentación de AppArmor.
- **Uso de IA**: Se empleó asistencia de IA para auditar configuraciones (SSH, `sudoers`, UFW, PAM, AppArmor)  y redactar/estructurar este `README.md`. Toda la administración final, pruebas en la VM y validación de seguridad fueron ejecutadas y verificadas manualmente.

</details>

## Description

**Born2beRoot** consists of provisioning, hardening, and auditing a Linux virtual machine under strict system administration, security, and monitoring rules, covering both the mandatory requirements and the bonus scope (LUKS + LVM partitioning, WordPress with `lighttpd` + MariaDB over HTTPS, and OpenLiteSpeed as the free-choice service).

<details>
<summary>🇬🇧 Continue in English</summary>


### OS selection and environment deviation

- **Chosen OS**: **Debian 13** (`6.12.122+deb13-amd64`), booting without a graphical desktop environment.
    - _Pros_: proven stability, extensive documentation, mature `APT` tooling, and low overhead compared to desktop setups.
    - _Cons_: older user-space packages than rolling distros and manual hardening effort (PAM, `sudoers`, TLS).
- **Hypervisor & deviation**: **QEMU/KVM** (`qemu:///session`, `virt-manager`) is used instead of VirtualBox due to host compatibility, with `127.0.0.1` port forwarding:
    - `4243 -> 4242` (SSH)
    - `8080 -> 80` (`lighttpd` / WordPress HTTPS)
    - `7080 -> 7080` (OpenLiteSpeed WebAdmin HTTPS)
    - `8088 -> 8088` (OpenLiteSpeed listener)
    - Disk image path for signature.txt verification: `/home/fradiaz/sgoinfre/born2beroot/born2beroot.qcow2` so `signature.txt` can be verified.
### Core design choices

- **Partitioning**: `vda` (20G) with `vda1` (`/boot`, 487M) and LUKS-encrypted `vda5` (`vda5_crypt`) backing `LVMGroup` (`root`, `swap`, `home`, `srv`, `tmp`, `var`, `var--log`).
- **Security policies**:
    - `PermitRootLogin no` over SSH (listening only on port `4242`).
    - `UFW` enabled with explicit TCP rules for `4242`, `80`, `7080`, and `8088`.
    - `pam_pwquality` and password aging (`2 / 30 / 7` days).
    - Hardened `/etc/sudoers.d/sudo_config` (`0440`, `passwd_tries=3`, `requiretty`, custom bad-password message, and full I/O logging in `/var/log/sudo/`).
    - AppArmor enforced and `systemd-ssh-generator` masked in `/etc/systemd/system-generators/`.
- **User management**: Primary user `fradiaz` in `sudo` and `user42`.
- **Installed services**:
    - _Mandatory_: `openssh-server`, `ufw`, `sudo`, `cron`, `apparmor`, and `/usr/local/bin/monitoring.sh` (`root:root`, `755`),.
    - _Bonus_: `LUKS+LVM` partitioning (2 pts), WordPress with `lighttpd` + PHP 8.4 CGI `(pcre.jit=0)` + `MariaDB` over TLSv1.3/HTTP/2 with SAN certificate in /etc/ssl/born2beroot/ (2 pts), and **OpenLiteSpeed** as the free-choice web server with WebAdmin on 7080 and listener on 8088 (1 pt; Apache2 and NGINX excluded).

### monitoring.sh documentation

The script `/usr/local/bin/monitoring.sh` (`root:root, 755`) runs from root's `crontab` on `@reboot` and every 10 minutes (`*/10`). It collects metrics in a single pass, writes an atomic snapshot to `/var/log/monitoring_last.txt` (`root:fradiaz, 0640`) for post-login display via `~/.bash_profile` without `NOPASSWD`, and broadcasts via `wall`.

| Metric | Underlying command | What it reports |
| :--- | :--- | :--- |
| `Architecture` | `uname -a` |Kernel, architecture, and OS string. |
| `CPU physical` / `vCPU` | `awk` en `/proc/cpuinfo` y `nproc` | Physical sockets (fallback `1`) and logical `CPUs`. |
| `Memory Usage` | `free --mega` + `awk` | Used, total (MB), and percentage in one read. |
| `Disk Usage` | `df -m -x tmpfs -x devtmpfs -x overlay` | Used (MB), total (`Gb`), and percentage excluding `/boot`. |
| `CPU load` | `vmstat 1 2` + `awk` | `100 - idle` from the second 1-second sample. |
| `Last boot` | `who -b` | Date and time of last system boot. |
| `LVM use` | `lsblk -n -o TYPE` | Checks whether any `lvm` volume is active. |
| `Connections TCP` | `ss -tan state established` | Count of active `ESTABLISHED TCP` connections. |
| `User log` | `who \| wc -l` | Number of active user sessions. |
| `Network` | `hostname -I` y `ip -o link show` | Primary IP address and MAC (`link/ether`). |
| `Sudo` | `journalctl _COMM=sudo` | Count of commands executed with `sudo` (`COMMAND=`). |


### Technical comparisons

|**Comparison**|**Option A**|**Option B**|**Project choice**|
|--------------|------------|------------|------------------|
|**Base OS**|**Debian** (`apt`, AppArmor profiles)|**Rocky Linux** (`dnf`, SELinux policies)|Debian for stability and `APT` familiarity.|
|**MAC framework**|**AppArmor** (path/profile-based)|**SELinux** (label/context-based)|AppArmor enabled on the Debian kernel.|
|**Firewall**|**UFW** (streamlined `netfilter`/`iptables` frontend)|**firewalld** (dynamic zones & D-Bus)|`UFW` for explicit TCP rule clarity.|
|**Virtualization**|**VirtualBox** (classic 42 subject target)|**UTM** (QEMU on macOS) / **QEMU/KVM**|QEMU/KVM (`qemu:///session`) for host compatibility.|

## Instructions

1. **Signature (`signature.txt`)**: From the repository root, compute the SHA-256 hash of the final disk image and do not modify it afterward:

```bash
sha256sum /home/fradiaz/sgoinfre/born2beroot/born2beroot.qcow2 > signature.txt
sha256sum -c signature.txt
```

2. **Boot & access**: Start the domain via `virt-manager` / `virsh`, unlock `vda5_crypt`, log in as `fradiaz`, and connect via SSH on `localhost:4243` (forwarded to `4242`).

### Verification commands (evaluation sheet)

```bash
# 1. Preliminaries & signature
ls -la signature.txt
sha256sum /home/fradiaz/sgoinfre/born2beroot/born2beroot.qcow2
diff -u <(awk '{print $1}' signature.txt) <(sha256sum /home/fradiaz/sgoinfre/born2beroot/born2beroot.qcow2 | awk '{print $1}')
```

```bash
# 2. Simple setup, OS, UFW, and SSH
uname -a
uname --kernel-version
cat /etc/os-release
ls /usr/bin/*session
sudo ufw status
sudo service ufw status
sudo service ssh status
```

```bash
# 3. Users, groups, and password policy
id fradiaz
getent group sudo user42
sudo adduser <new_user>
sudo addgroup <new_group>
sudo adduser <new_user> <new_group>
id <new_user>
sudo chage -l root fradiaz <new_user>
```

```bash
# 4. Hostname & partitions (LVM + LUKS)
hostname
cat /etc/hostname
sudo nano /etc/hostname
cat /etc/hostname
# Temporary hostname test & restore after reboot:
# sudo hostnamectl set-hostname <login>42 && sudo reboot
# sudo hostnamectl set-hostname fradiaz42 && sudo reboot
lsblk -f
df -hT
```

```bash
# 5. Sudo & audit logs
which sudo
sudo adduser <new_user> sudo
getent group sudo
sudo visudo -c
sudo cat /etc/sudoers.d/sudo_config
sudo ls -la /var/log/sudo/
sudo cat /var/log/sudo/sudo_config
```

```bash
# 6. UFW (including temporary 8080 add & delete)
which ufw
dpkg -s ufw
sudo ufw status numbered
sudo ufw allow 8080/tcp
sudo ufw status numbered
sudo ufw delete <num_rule>
sudo ufw status numbered
```

```bash
# 7. SSH (port 4242 & root lock)
sudo ss -tlnp | grep 4242
which ssh
ssh -p 4243 fradiaz@127.0.0.1
ssh -p 4243 root@127.0.0.1
```

```bash
# 8. Monitoring & cron (1-min test & boot disable without editing the script)
cat /usr/local/bin/monitoring.sh
ls -la /usr/local/bin/monitoring.sh
sudo crontab -l
sudo crontab -u root -e
sudo journalctl -u cron -b --no-pager | grep monitoring.sh
```

```bash
# 9. Bonus: WordPress (lighttpd + MariaDB + HTTPS) & OpenLiteSpeed
curl -vkI [https://127.0.0.1:8080/](https://127.0.0.1:8080/)
curl -vkI [https://127.0.0.1:7080/](https://127.0.0.1:7080/)
curl -i [http://127.0.0.1:8088/](http://127.0.0.1:8088/)
```

## Resources

- Official Debian documentation (`debian.org/doc`), `man 5 sudoers`, `man 8 ufw`, `man 8 cryptsetup`, `man 8 lvm`, `man 5 crontab`, and AppArmor documentation.
- **AI usage**: AI assistance was used to audit configurations (SSH, `sudoers`, UFW, PAM, AppArmor), troubleshoot QEMU/KVM boot/service issues (`systemd-ssh-generator`, `pcre.jit=0`, `hostfwd`), and draft/structure this `README.md`. All final administration, VM testing, and security checks were executed and verified manually.
</details>
