import axios from 'axios'

export const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || '',
  timeout: 120000,
})

api.interceptors.request.use(config => {
  let token = localStorage.getItem('thamthuoc-session-v1')
  if (!token || !/^[0-9a-f]{64}$/.test(token)) {
    token = Array.from(crypto.getRandomValues(new Uint8Array(32)), x => x.toString(16).padStart(2, '0')).join('')
    localStorage.setItem('thamthuoc-session-v1', token)
  }
  config.headers.set('X-Client-Token', token)
  return config
})

api.interceptors.response.use(
  response => response,
  error => {
    const status = error?.response?.status
    if (!error?.response) {
      error.userMessage = 'Không thể kết nối đến dịch vụ. Vui lòng kiểm tra kết nối và thử lại.'
    } else if (status === 401) {
      error.userMessage = 'Phiên truy cập không hợp lệ. Vui lòng tải lại trang.'
    } else if (status === 404) {
      error.userMessage = 'Không tìm thấy thông tin cần tìm.'
    } else if (status === 422) {
      error.userMessage = 'Thông tin nhập vào chưa phù hợp. Vui lòng kiểm tra lại.'
    } else if (status >= 500) {
      error.userMessage = 'Đã xảy ra lỗi khi xử lý yêu cầu. Vui lòng thử lại sau.'
    } else {
      error.userMessage = 'Không thể hoàn thành yêu cầu. Vui lòng thử lại.'
    }
    return Promise.reject(error)
  },
)

export const getHealth = async () => (await api.get('/health')).data
