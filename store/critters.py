# Cute animal characters for Peekaboom, drawn in the same thick-outline style as the mode icons.
K = "#2B1A3F"
O = f'stroke="{K}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"'
T = f'stroke="{K}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"'

def face(cx=32, cy=38, eye=7.5, mouth="smile", blush="#FF9FC2", ey=0):
    e = (f'<circle cx="{cx-eye}" cy="{cy-2+ey}" r="3" fill="{K}"/><circle cx="{cx+eye}" cy="{cy-2+ey}" r="3" fill="{K}"/>'
         f'<circle cx="{cx-eye+1}" cy="{cy-3+ey}" r="1" fill="#fff"/><circle cx="{cx+eye+1}" cy="{cy-3+ey}" r="1" fill="#fff"/>'
         f'<ellipse cx="{cx-eye-4}" cy="{cy+4}" rx="3.2" ry="2.2" fill="{blush}" opacity=".85"/><ellipse cx="{cx+eye+4}" cy="{cy+4}" rx="3.2" ry="2.2" fill="{blush}" opacity=".85"/>')
    m = f'<path d="M{cx-3} {cy+4}q3 3 6 0" fill="none" {T}/>' if mouth == "smile" else mouth
    return e + m

C = {}
C["bunny"] = ("Bunny", "#FFE3EC",
  f'<path d="M22 28C18 16 18 4 24 4s8 12 6 24" fill="#FFF6F0" {O}/><path d="M24.5 24C22.5 16 22.5 9 24.5 9s3 7 2.5 15" fill="#FFB3C7"/>'
  f'<path d="M42 28c4-12 4-24-2-24s-8 12-6 24" fill="#FFF6F0" {O}/><path d="M39.5 24c2-8 2-15 0-15s-3 7-2.5 15" fill="#FFB3C7"/>'
  f'<ellipse cx="32" cy="40" rx="19" ry="17" fill="#FFF6F0" {O}/>' + face(mouth=f'<path d="M30 42.5q2 2 4 0M32 40.5v2" fill="none" {T}/><ellipse cx="32" cy="40" rx="1.8" ry="1.3" fill="#FF8FAE"/>'))
C["fox"] = ("Fox", "#FFE2CC",
  f'<path d="M13 14l10 12-8 6zM51 14l-10 12 8 6z" fill="#FF8A3D" {O}/><path d="M15.5 18l4 6-3 2zM48.5 18l-4 6 3 2z" fill="{K}"/>'
  f'<path d="M12 30c0-10 9-14 20-14s20 4 20 14c0 14-9 25-20 25S12 44 12 30z" fill="#FF8A3D" {O}/>'
  f'<path d="M13 33c6 0 12 4 19 12 7-8 13-12 19-12-1 11-9 22-19 22s-18-11-19-22z" fill="#FFF6F0" {T}/>'
  + face(cy=36) + f'<ellipse cx="32" cy="41" rx="2.6" ry="1.9" fill="{K}"/>')
C["frog"] = ("Frog", "#DDF5D6",
  f'<circle cx="21" cy="20" r="9" fill="#7ED67A" {O}/><circle cx="43" cy="20" r="9" fill="#7ED67A" {O}/>'
  f'<path d="M8 40c0-12 10-18 24-18s24 6 24 18c0 10-10 16-24 16S8 50 8 40z" fill="#7ED67A" {O}/>'
  f'<circle cx="21" cy="20" r="5" fill="#fff" {T}/><circle cx="43" cy="20" r="5" fill="#fff" {T}/><circle cx="22" cy="21" r="2.4" fill="{K}"/><circle cx="44" cy="21" r="2.4" fill="{K}"/>'
  f'<path d="M22 42q10 7 20 0" fill="none" {T}/><ellipse cx="16" cy="38" rx="3.4" ry="2.3" fill="#FF9FC2" opacity=".85"/><ellipse cx="48" cy="38" rx="3.4" ry="2.3" fill="#FF9FC2" opacity=".85"/>')
C["panda"] = ("Panda", "#E9E6F2",
  f'<circle cx="16" cy="20" r="7.5" fill="#3A3450" {O}/><circle cx="48" cy="20" r="7.5" fill="#3A3450" {O}/>'
  f'<ellipse cx="32" cy="37" rx="21" ry="19" fill="#fff" {O}/>'
  f'<ellipse cx="23.5" cy="35" rx="5.5" ry="6.5" fill="#3A3450" transform="rotate(-25 23.5 35)"/><ellipse cx="40.5" cy="35" rx="5.5" ry="6.5" fill="#3A3450" transform="rotate(25 40.5 35)"/>'
  f'<circle cx="24.5" cy="34.5" r="2" fill="#fff"/><circle cx="39.5" cy="34.5" r="2" fill="#fff"/><ellipse cx="32" cy="42" rx="2.6" ry="1.8" fill="{K}"/><path d="M29 45q3 2.5 6 0" fill="none" {T}/>'
  f'<ellipse cx="17" cy="44" rx="3.2" ry="2.2" fill="#FF9FC2" opacity=".85"/><ellipse cx="47" cy="44" rx="3.2" ry="2.2" fill="#FF9FC2" opacity=".85"/>')
C["cat"] = ("Cat", "#ECE4FF",
  f'<path d="M12 30L14 10l13 10zM52 30L50 10 37 20z" fill="#B9A6E8" {O}/><path d="M16 24l1-9 6 5zM48 24l-1-9-6 5z" fill="#FFB3C7"/>'
  f'<ellipse cx="32" cy="37" rx="21" ry="18" fill="#B9A6E8" {O}/>'
  + face(cy=37, mouth=f'<path d="M28 42q2 2.4 4 0q2 2.4 4 0" fill="none" {T}/><path d="M30.5 39.5h3l-1.5 1.8z" fill="#FF8FAE" {T}/>')
  + f'<path d="M10 38h7M10 42l7-1M54 38h-7M54 42l-7-1" stroke="{K}" stroke-width="1.6" stroke-linecap="round"/>')
C["bear"] = ("Bear", "#F3E3D2",
  f'<circle cx="15" cy="20" r="8" fill="#C48A5A" {O}/><circle cx="49" cy="20" r="8" fill="#C48A5A" {O}/><circle cx="15" cy="20" r="3.5" fill="#E9B98C"/><circle cx="49" cy="20" r="3.5" fill="#E9B98C"/>'
  f'<ellipse cx="32" cy="37" rx="21" ry="19" fill="#C48A5A" {O}/><ellipse cx="32" cy="44" rx="9" ry="7" fill="#F2D3B0" {T}/>'
  + face(cy=36, eye=8, mouth=f'<path d="M29.5 46q2.5 2.2 5 0" fill="none" {T}/>') + f'<ellipse cx="32" cy="41.5" rx="3" ry="2.1" fill="{K}"/>')
C["penguin"] = ("Penguin", "#DCE6FF",
  f'<ellipse cx="32" cy="35" rx="21" ry="21" fill="#3D4A7A" {O}/>'
  f'<path d="M14 38c0-10 7-16 13-14 2.4.8 3.6 2.6 5 2.6s2.6-1.8 5-2.6c6-2 13 4 13 14 0 9-8 16-18 16S14 47 14 38z" fill="#fff" {T}/>'
  + face(cy=38, mouth="") + f'<path d="M28.5 42h7l-3.5 4z" fill="#FFB13D" {T}/>'
  f'<path d="M30 14q2-5 4 0" fill="none" {T}/>')
C["chick"] = ("Chick", "#FFF4C7",
  f'<path d="M30 15c-1-6 3-9 5-7-3 1-2 4-1 6M34 15c2-5 6-6 7-3" fill="none" {O}/>'
  f'<ellipse cx="32" cy="36" rx="20" ry="20" fill="#FFD84D" {O}/>'
  + face(cy=35, mouth="") + f'<path d="M28 40l4 4 4-4z" fill="#FF9A3D" {T}/>'
  f'<path d="M12 40q-4 2-3 6M52 40q4 2 3 6" fill="none" {T}/>')

def svg(k, size=None):
    s = f' width="{size}" height="{size}"' if size else ""
    return f'<svg viewBox="0 0 64 64"{s} xmlns="http://www.w3.org/2000/svg">{C[k][2]}</svg>'
