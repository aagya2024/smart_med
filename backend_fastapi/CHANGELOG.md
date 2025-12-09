# CHANGELOG - Appointy FastAPI Backend Migration

## Version 1.0.0 — FastAPI Backend (2025-12-09)

Complete migration of the Appointy doctor appointment booking system backend from **Node.js/Express.js** to **Python/FastAPI**.

---

## Summary of Changes

| Category | Files Created | Lines of Code |
|----------|--------------|---------------|
| Core Infrastructure | 6 | ~250 |
| Data Models | 4 | ~180 |
| Authentication | 1 | ~95 |
| Services | 5 | ~450 |
| Routers | 4 | ~200 |
| Schemas | 1 | ~25 |
| Configuration | 2 | ~30 |
| **TOTAL** | **23 files** | **~1,230 lines** |

---

## Files Created

### Root Level

#### [main.py](file:///c:/Users/Aagya/Desktop/Appointy/backend_fastapi/main.py)
**Purpose**: FastAPI application entry point

**Key Components**:
- `lifespan()` async context manager for startup/shutdown events
- MongoDB connection via Motor (async)
- Redis connection for session management
- Cloudinary configuration for image uploads
- CORS middleware with permissive settings
- Router registration for `/api/user`, `/api/doctor`, `/api/admin`
- Health check endpoints: `/` and `/test-db`

**Express.js Equivalent**: `server.js`

---

#### [requirements.txt](file:///c:/Users/Aagya/Desktop/Appointy/backend_fastapi/requirements.txt)
**Purpose**: Python package dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| `fastapi` | ≥0.104.0 | Web framework |
| `uvicorn[standard]` | ≥0.24.0 | ASGI server |
| `motor` | ≥3.3.0 | Async MongoDB driver |
| `pydantic` | ≥2.5.0 | Data validation |
| `pydantic-settings` | ≥2.1.0 | Environment config |
| `python-jose[cryptography]` | ≥3.3.0 | JWT handling |
| `passlib[bcrypt]` | ≥1.7.4 | Password hashing |
| `python-multipart` | ≥0.0.6 | File uploads |
| `cloudinary` | ≥1.36.0 | Image hosting |
| `razorpay` | ≥1.4.1 | Payment gateway |
| `redis` | ≥5.0.0 | Session storage |
| `email-validator` | ≥2.1.0 | Email validation |

**Express.js Equivalent**: `package.json`

---

#### [.env](file:///c:/Users/Aagya/Desktop/Appointy/backend_fastapi/.env)
**Purpose**: Environment configuration

| Variable | Description |
|----------|-------------|
| `MONGO_URI` | MongoDB Atlas connection string |
| `JWT_SECRET` | Secret key for JWT token signing |
| `RAZORPAY_KEY_ID` | Razorpay test API key ID |
| `RAZORPAY_KEY_SECRET` | Razorpay test API secret |
| `STRIPE_*` | Stripe keys (optional) |
| `CURRENCY` | Payment currency (INR) |
| `PORT` | Server port (8000) |
| `REDIS_URL` | Redis Cloud connection URL |
| `ADMIN_EMAIL` | Admin login email |
| `ADMIN_PASSWORD` | Admin login password |
| `CLOUDINARY_*` | Cloudinary API credentials |

---

### Core Module (`app/core/`)

#### [config.py](file:///c:/Users/Aagya/Desktop/Appointy/backend_fastapi/app/core/config.py)
**Purpose**: Centralized settings using Pydantic Settings

```python
class Settings(BaseSettings):
    MONGO_URI: str
    JWT_SECRET: str
    JWT_ALGORITHM: str = "HS256"
    RAZORPAY_KEY_ID: str
    RAZORPAY_KEY_SECRET: str
    ...
```

**Features**:
- Type-safe environment variables
- Default values for optional settings
- Cached settings via `@lru_cache()`

**Express.js Equivalent**: `dotenv/config` + `process.env.*`

---

#### [database.py](file:///c:/Users/Aagya/Desktop/Appointy/backend_fastapi/app/core/database.py)
**Purpose**: Async MongoDB connection with Motor

**Functions**:
| Function | Description |
|----------|-------------|
| `connect_to_mongo()` | Establish connection on startup |
| `close_mongo_connection()` | Clean disconnect on shutdown |
| `get_database()` | Get database instance |
| `get_users_collection()` | Access `users` collection |
| `get_doctors_collection()` | Access `doctors` collection |
| `get_appointments_collection()` | Access `appointments` collection |

**Express.js Equivalent**: `config/mongodb.js`

---

#### [redis.py](file:///c:/Users/Aagya/Desktop/Appointy/backend_fastapi/app/core/redis.py)
**Purpose**: Async Redis client for session management

**Functions**:
| Function | Description |
|----------|-------------|
| `connect_to_redis()` | Establish connection on startup |
| `close_redis_connection()` | Clean disconnect on shutdown |
| `store_session(user_id, token, expires)` | Store user session |
| `get_session(user_id)` | Retrieve session token |
| `delete_session(user_id)` | Invalidate session |
| `is_token_valid(user_id, token)` | Validate token against Redis |

**Express.js Equivalent**: `redis.js`

---

#### [security.py](file:///c:/Users/Aagya/Desktop/Appointy/backend_fastapi/app/core/security.py)
**Purpose**: Password hashing and JWT operations

**Functions**:
| Function | Description |
|----------|-------------|
| `verify_password(plain, hashed)` | Compare password with bcrypt hash |
| `get_password_hash(password)` | Generate bcrypt hash |
| `create_access_token(data, expires)` | Create JWT token |
| `create_admin_token(email, password)` | Create admin token (Express pattern) |
| `verify_token(token)` | Decode and validate JWT |
| `verify_admin_token(token)` | Validate admin JWT (email+password) |

**Express.js Equivalent**: `bcrypt` + `jsonwebtoken` usage in controllers

---

#### [cloudinary_config.py](file:///c:/Users/Aagya/Desktop/Appointy/backend_fastapi/app/core/cloudinary_config.py)
**Purpose**: Cloudinary SDK configuration and upload helpers

**Functions**:
| Function | Description |
|----------|-------------|
| `configure_cloudinary()` | Initialize SDK with credentials |
| `upload_image(file_path)` | Upload from file path |
| `upload_image_from_bytes(bytes, filename)` | Upload from memory |

**Express.js Equivalent**: `config/cloudinary.js` + `cloudinary.uploader.upload()`

---

### Models Module (`app/models/`)

#### [user.py](file:///c:/Users/Aagya/Desktop/Appointy/backend_fastapi/app/models/user.py)
**Purpose**: Pydantic models for User entity

| Model | Fields | Usage |
|-------|--------|-------|
| `Address` | `line1`, `line2` | Nested address object |
| `UserBase` | `name`, `email`, `phone`, `address`, `gender`, `dob`, `image` | Base fields |
| `UserCreate` | `name`, `email`, `password` | Registration request |
| `UserLogin` | `email`, `password` | Login request |
| `UserUpdate` | Optional fields | Profile update request |
| `UserInDB` | Base + `id`, `password` | Database document |
| `UserResponse` | Base + `id` (no password) | API response |

**Express.js Equivalent**: `models/userModel.js` (Mongoose schema)

---

#### [doctor.py](file:///c:/Users/Aagya/Desktop/Appointy/backend_fastapi/app/models/doctor.py)
**Purpose**: Pydantic models for Doctor entity

| Model | Fields | Usage |
|-------|--------|-------|
| `DoctorAddress` | `line1`, `line2` | Nested address |
| `DoctorBase` | `name`, `email`, `image`, `speciality`, `degree`, `experience`, `about`, `available`, `fees`, `slots_booked`, `address`, `date` | Base fields |
| `DoctorCreate` | Required fields + `password`, `address` (JSON string) | Add doctor request |
| `DoctorLogin` | `email`, `password` | Login request |
| `DoctorUpdate` | `fees`, `address`, `available`, `about` | Profile update |
| `DoctorInDB` | Base + `id`, `password` | Database document |
| `DoctorResponse` | All fields except password | API response |
| `DoctorPublicResponse` | Public fields only | Public listing |

**Express.js Equivalent**: `models/doctorModel.js`

---

#### [appointment.py](file:///c:/Users/Aagya/Desktop/Appointy/backend_fastapi/app/models/appointment.py)
**Purpose**: Pydantic models for Appointment entity

| Model | Fields | Usage |
|-------|--------|-------|
| `AppointmentBase` | `userId`, `docId`, `slotDate`, `slotTime`, `userData`, `docData`, `amount`, `date`, `cancelled`, `payment`, `isCompleted` | Base fields |
| `AppointmentCreate` | `docId`, `slotDate`, `slotTime` | Booking request |
| `AppointmentInDB` | Base + `id` | Database document |
| `AppointmentResponse` | All fields | API response |
| `AppointmentCancel` | `appointmentId` | Cancel request |
| `PaymentRequest` | `appointmentId` | Payment initiation |
| `RazorpayVerify` | `razorpay_order_id` | Payment verification |

**Express.js Equivalent**: `models/appointmentModel.js`

---

### Dependencies Module (`app/dependencies/`)

#### [auth.py](file:///c:/Users/Aagya/Desktop/Appointy/backend_fastapi/app/dependencies/auth.py)
**Purpose**: Authentication dependencies matching Express middleware

| Dependency | Header | Description |
|------------|--------|-------------|
| `get_current_user` | `token` | Validates user JWT, returns `user_id` |
| `get_current_doctor` | `authorization` or `dtoken` | Validates doctor JWT, returns `doc_id` |
| `get_current_admin` | `atoken` | Validates admin token (email+password pattern) |

**Key Features**:
- Custom header extraction (not standard Bearer scheme) to match Express.js
- Optional Redis session validation
- Proper HTTP 401 responses with Express.js-compatible error format

**Express.js Equivalent**: `middlewares/authUser.js`, `middlewares/authDoctor.js`, `middlewares/authAdmin.js`

---

### Services Module (`app/services/`)

#### [user_service.py](file:///c:/Users/Aagya/Desktop/Appointy/backend_fastapi/app/services/user_service.py)
**Purpose**: User business logic

| Function | Description |
|----------|-------------|
| `register_user(name, email, password)` | Create new user with hashed password |
| `login_user(email, password)` | Authenticate and return JWT |
| `get_user_profile(user_id)` | Fetch user data (exclude password) |
| `update_user_profile(...)` | Update name, phone, address, dob, gender, image |
| `book_appointment(user_id, doc_id, slot_date, slot_time)` | Create appointment, update doctor slots |
| `list_user_appointments(user_id)` | Get all user appointments |
| `cancel_user_appointment(user_id, appointment_id)` | Cancel and release slot |

**Express.js Equivalent**: `controllers/userController.js`

---

#### [doctor_service.py](file:///c:/Users/Aagya/Desktop/Appointy/backend_fastapi/app/services/doctor_service.py)
**Purpose**: Doctor business logic

| Function | Description |
|----------|-------------|
| `login_doctor(email, password)` | Authenticate doctor |
| `get_doctor_appointments(doc_id)` | Get doctor's appointments |
| `cancel_doctor_appointment(doc_id, appointment_id)` | Cancel with ownership check |
| `complete_doctor_appointment(doc_id, appointment_id)` | Mark as completed |
| `get_all_doctors()` | Public doctor list (no sensitive data) |
| `change_doctor_availability(doc_id)` | Toggle availability |
| `get_doctor_profile(doc_id)` | Fetch profile (exclude password) |
| `update_doctor_profile(doc_id, fees, address, available, about)` | Update profile |
| `get_doctor_dashboard(doc_id)` | Earnings, patient count, latest appointments |

**Express.js Equivalent**: `controllers/doctorController.js`

---

#### [admin_service.py](file:///c:/Users/Aagya/Desktop/Appointy/backend_fastapi/app/services/admin_service.py)
**Purpose**: Admin business logic

| Function | Description |
|----------|-------------|
| `login_admin(email, password)` | Validate against env credentials |
| `add_doctor(...)` | Create doctor with image upload |
| `get_all_doctors_admin()` | Full doctor list for admin |
| `get_all_appointments_admin()` | All appointments |
| `cancel_appointment_admin(appointment_id)` | Cancel any appointment |
| `change_doctor_availability_admin(doc_id)` | Toggle any doctor |
| `get_admin_dashboard()` | Doctor/patient/appointment counts |

**Express.js Equivalent**: `controllers/adminController.js`

---

#### [payment_service.py](file:///c:/Users/Aagya/Desktop/Appointy/backend_fastapi/app/services/payment_service.py)
**Purpose**: Razorpay payment integration

| Function | Description |
|----------|-------------|
| `create_razorpay_order(appointment_id)` | Create order with amount in paise |
| `verify_razorpay_payment(razorpay_order_id)` | Verify and mark appointment as paid |

**Express.js Equivalent**: Razorpay calls in `controllers/userController.js`

---

### Routers Module (`app/routers/`)

#### [user.py](file:///c:/Users/Aagya/Desktop/Appointy/backend_fastapi/app/routers/user.py)
**Purpose**: User API endpoints

| Endpoint | Method | Auth | Description |
|----------|--------|------|-------------|
| `/api/user/register` | POST | No | Create account |
| `/api/user/login` | POST | No | Get JWT token |
| `/api/user/get-profile` | GET | Yes | Get profile |
| `/api/user/update-profile` | POST | Yes | Update with image |
| `/api/user/book-appointment` | POST | Yes | Book appointment |
| `/api/user/appointments` | GET | Yes | List appointments |
| `/api/user/cancel-appointment` | POST | Yes | Cancel booking |
| `/api/user/payment-razorpay` | POST | Yes | Create Razorpay order |
| `/api/user/verifyRazorpay` | POST | Yes | Verify payment |

**Express.js Equivalent**: `routes/userRoute.js`

---

#### [doctor.py](file:///c:/Users/Aagya/Desktop/Appointy/backend_fastapi/app/routers/doctor.py)
**Purpose**: Doctor API endpoints

| Endpoint | Method | Auth | Description |
|----------|--------|------|-------------|
| `/api/doctor/login` | POST | No | Doctor login |
| `/api/doctor/list` | GET | No | Public doctor list |
| `/api/doctor/appointments` | GET | Yes | Doctor's appointments |
| `/api/doctor/cancel-appointment` | POST | Yes | Cancel appointment |
| `/api/doctor/complete-appointment` | POST | Yes | Mark completed |
| `/api/doctor/change-availability` | POST | Yes | Toggle availability |
| `/api/doctor/dashboard` | GET | Yes | Dashboard data |
| `/api/doctor/profile` | GET | Yes | Get profile |
| `/api/doctor/update-profile` | POST | Yes | Update profile |

**Express.js Equivalent**: `routes/doctorRoute.js`

---

#### [admin.py](file:///c:/Users/Aagya/Desktop/Appointy/backend_fastapi/app/routers/admin.py)
**Purpose**: Admin API endpoints

| Endpoint | Method | Auth | Description |
|----------|--------|------|-------------|
| `/api/admin/login` | POST | No | Admin login |
| `/api/admin/add-doctor` | POST | Yes | Add new doctor |
| `/api/admin/all-doctors` | GET | Yes | List all doctors |
| `/api/admin/change-availability` | POST | Yes | Toggle doctor |
| `/api/admin/appointments` | GET | Yes | All appointments |
| `/api/admin/cancel-appointment` | POST | Yes | Cancel any appointment |
| `/api/admin/dashboard` | GET | Yes | Admin dashboard |

**Express.js Equivalent**: `routes/adminRoute.js`

---

### Schemas Module (`app/schemas/`)

#### [response.py](file:///c:/Users/Aagya/Desktop/Appointy/backend_fastapi/app/schemas/response.py)
**Purpose**: Standardized API response models

```python
class APIResponse(BaseModel):
    success: bool
    message: Optional[str] = None
    token: Optional[str] = None
    userData: Optional[Any] = None
    profileData: Optional[Any] = None
    doctors: Optional[Any] = None
    appointments: Optional[Any] = None
    dashData: Optional[Any] = None
    order: Optional[Any] = None
```

**Matches Express.js response format**: `{ success: boolean, message?: string, ... }`

---

## Technology Mapping

| Express.js | FastAPI | Notes |
|------------|---------|-------|
| `express()` | `FastAPI()` | App instance |
| `app.use(cors())` | `CORSMiddleware` | CORS handling |
| `app.use(express.json())` | Built-in | JSON parsing |
| `express.Router()` | `APIRouter()` | Route grouping |
| `req.body` | Pydantic model | Request parsing |
| `req.headers` | `Request.headers` | Header access |
| `req.file` | `UploadFile` | File uploads |
| `res.json()` | Return dict | Response |
| `async (req, res) => {}` | `async def endpoint()` | Handler |
| Middleware function | `Depends()` | Dependencies |
| `mongoose` | `motor` | MongoDB driver |
| `bcrypt` | `passlib[bcrypt]` | Password hashing |
| `jsonwebtoken` | `python-jose` | JWT |
| `multer` | `python-multipart` | Multipart |
| `validator` | `email-validator` | Validation |

---

## API Response Format Compatibility

All endpoints maintain the Express.js response format:

```json
{
  "success": true|false,
  "message": "Optional message",
  "token": "JWT token (login/register)",
  "userData": { ... },
  "profileData": { ... },
  "doctors": [ ... ],
  "appointments": [ ... ],
  "dashData": { ... },
  "order": { ... }
}
```

---

## Authentication Header Compatibility

| User Type | Express.js Header | FastAPI Header |
|-----------|------------------|----------------|
| User | `token` | `token` |
| Doctor | `authorization` or `dtoken` | `authorization` or `dtoken` |
| Admin | `atoken` | `atoken` |

---

## Running the Application

### Development
```bash
cd c:\Users\Aagya\Desktop\Appointy\backend_fastapi
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

### Production
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

### API Documentation
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- OpenAPI JSON: http://localhost:8000/openapi.json

---

## Original Express.js Files (Unchanged)

The original backend remains at `c:\Users\Aagya\Desktop\Appointy\backend\` and is unmodified:

```
backend/
├── .env
├── package.json
├── server.js
├── redis.js
├── config/
│   ├── mongodb.js
│   └── cloudinary.js
├── controllers/
│   ├── adminController.js
│   ├── doctorController.js
│   └── userController.js
├── middlewares/
│   ├── authAdmin.js
│   ├── authDoctor.js
│   ├── authUser.js
│   └── multer.js
├── models/
│   ├── appointmentModel.js
│   ├── doctorModel.js
│   └── userModel.js
└── routes/
    ├── adminRoute.js
    ├── doctorRoute.js
    └── userRoute.js
```

---

## Rollback Procedure

If issues arise with the FastAPI backend:

1. Stop FastAPI server: `Ctrl+C`
2. Start Express.js server:
   ```bash
   cd c:\Users\Aagya\Desktop\Appointy\backend
   npm start
   ```
3. Update frontend API base URL back to `http://localhost:4000`

---

## Environment Variables Required

```env
# Required
MONGO_URI=mongodb+srv://...
JWT_SECRET=<64-char-hex-string>
RAZORPAY_KEY_ID=rzp_test_...
RAZORPAY_KEY_SECRET=...
REDIS_URL=redis://...
ADMIN_EMAIL=admin@appointy.com
ADMIN_PASSWORD=<secure-password>

# Required for image uploads
CLOUDINARY_NAME=<cloud-name>
CLOUDINARY_API_KEY=<api-key>
CLOUDINARY_SECRET_KEY=<secret>

# Optional
CURRENCY=INR
PORT=8000
STRIPE_PUBLISHABLE_KEY=pk_test_...
STRIPE_API_KEY=sk_test_...
```

---

*Documentation generated: 2025-12-09*
*Migration author: Antigravity AI*
*Project: Appointy - Doctor Appointment Booking System*
