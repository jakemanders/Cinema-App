import datetime
import tkinter as tk
from tkinter import messagebox

try:
    from .movie_service import MovieService
    from .reservation_service import ReservationService
    from .showtime_service import ShowtimeService
    from .ticket_service import TicketService
    from .user_service import UserService
    from .data_store import DataStore
    from .movie import Movie
    from .seat import Seat
    from .showtime import Showtime
except ImportError:
    from movie_service import MovieService
    from reservation_service import ReservationService
    from showtime_service import ShowtimeService
    from ticket_service import TicketService
    from user_service import UserService
    from data_store import DataStore
    from movie import Movie
    from seat import Seat
    from showtime import Showtime


class CinemaAppGUI:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Cinema Booking System")
        self.root.geometry("760x560")
        self.root.configure(bg="#f4f6f8")

        self.movie_service = MovieService()
        self.showtime_service = ShowtimeService()
        self.reservation_service = ReservationService()
        self.ticket_service = TicketService()
        self.user_service = UserService()
        self.data_store = DataStore()

        self.current_user = None
        self.is_admin = False
        self.selected_movie = None
        self.selected_showtime = None
        self.selected_date = datetime.date.today().isoformat()
        self.selected_seat_ids: list[str] = []
        self.selected_ticket_ids: list[int] = []
        self.seat_buttons: dict[str, tk.Button] = {}

        self.main_frame = tk.Frame(self.root, bg="#f4f6f8")
        self.main_frame.pack(fill="both", expand=True)

        if not self.data_store.load_state(
            self.user_service,
            self.movie_service,
            self.showtime_service,
            self.ticket_service,
        ):
            self._load_demo_data()

        self.root.protocol("WM_DELETE_WINDOW", self._on_close)
        self.login_screen()

    def _load_demo_data(self) -> None:
        today = datetime.date.today()
        movie_1 = Movie(
            movie_id=1,
            title="Galactic Journey",
            description="A sci-fi adventure through a future solar system.",
            age_rating="PG-13",
            duration_minutes=125,
            release_date=str(today + datetime.timedelta(days=1)),
            genre="Sci-Fi",
        )
        movie_2 = Movie(
            movie_id=2,
            title="Midnight Melody",
            description="A character-driven drama about music and second chances.",
            age_rating="PG",
            duration_minutes=98,
            release_date=str(today + datetime.timedelta(days=2)),
            genre="Drama",
        )

        self.movie_service.add_movie(movie_1)
        self.movie_service.add_movie(movie_2)

        self.showtime_service.add_showtime(
            Showtime(
                showtime_id=1,
                movie_id=1,
                theatre_number=1,
                start_time=f"{today + datetime.timedelta(days=1)} 18:30",
                seats=self._build_seats(20),
            )
        )
        self.showtime_service.add_showtime(
            Showtime(
                showtime_id=2,
                movie_id=1,
                theatre_number=1,
                start_time=f"{today + datetime.timedelta(days=2)} 21:00",
                seats=self._build_seats(18),
            )
        )
        self.showtime_service.add_showtime(
            Showtime(
                showtime_id=3,
                movie_id=2,
                theatre_number=2,
                start_time=f"{today + datetime.timedelta(days=3)} 19:15",
                seats=self._build_seats(24),
            )
        )

        reserved = self.showtime_service.get_showtime(1).get_seat("A1")
        if reserved:
            reserved.mark_reserved()

    def _build_seats(self, count: int) -> list[Seat]:
        seats: list[Seat] = []
        row_letter = ord("A")
        for index in range(1, count + 1):
            row = chr(row_letter + ((index - 1) // 6))
            seat_id = f"{row}{((index - 1) % 6) + 1}"
            seats.append(Seat(seat_id))
        return seats

    def clear(self) -> None:
        for widget in self.main_frame.winfo_children():
            widget.destroy()

    def login_screen(self) -> None:
        self.clear()

        title = tk.Label(
            self.main_frame,
            text="Cinema Booking System",
            font=("Segoe UI", 22, "bold"),
            bg="#f4f6f8",
            fg="#1f2937",
        )
        title.pack(pady=(30, 10))

        prompt = tk.Label(
            self.main_frame,
            text="Login with an existing account or register a new one.",
            font=("Segoe UI", 11),
            bg="#f4f6f8",
            fg="#4b5563",
        )
        prompt.pack(pady=(0, 20))

        form_frame = tk.Frame(self.main_frame, bg="#f4f6f8")
        form_frame.pack(pady=10)

        tk.Label(form_frame, text="Username", bg="#f4f6f8").grid(row=0, column=0, sticky="w")
        username_entry = tk.Entry(form_frame, width=30)
        username_entry.grid(row=1, column=0, pady=(0, 12))

        tk.Label(form_frame, text="Password", bg="#f4f6f8").grid(row=2, column=0, sticky="w")
        password_entry = tk.Entry(form_frame, show="*", width=30)
        password_entry.grid(row=3, column=0, pady=(0, 18))

        login_button = tk.Button(
            form_frame,
            text="Login",
            width=26,
            bg="#2563eb",
            fg="white",
            command=lambda: self._attempt_login(username_entry.get(), password_entry.get()),
        )
        login_button.grid(row=4, column=0)

        register_button = tk.Button(
            form_frame,
            text="Register new account",
            width=26,
            bg="#10b981",
            fg="white",
            command=self.register_screen,
        )
        register_button.grid(row=5, column=0, pady=(10, 0))

        help_label = tk.Label(
            self.main_frame,
            text="Admin: admin/admin  |  Register to create your own account",
            bg="#f4f6f8",
            fg="#6b7280",
            font=("Segoe UI", 9),
        )
        help_label.pack(pady=(14, 0))

    def _attempt_login(self, username: str, password: str) -> None:
        user = self.user_service.authenticate(username, password)
        if not user:
            messagebox.showerror(
                "Login failed",
                "Invalid credentials. Please register or try admin/admin.",
            )
            return
        self.current_user = user
        self.is_admin = getattr(user, "role", "customer") == "admin"
        self.home_screen()

    def register_screen(self) -> None:
        self.clear()

        title = tk.Label(
            self.main_frame,
            text="Create a new account",
            font=("Segoe UI", 22, "bold"),
            bg="#f4f6f8",
            fg="#1f2937",
        )
        title.pack(pady=(30, 10))

        form_frame = tk.Frame(self.main_frame, bg="#f4f6f8")
        form_frame.pack(pady=10)

        tk.Label(form_frame, text="Username", bg="#f4f6f8").grid(row=0, column=0, sticky="w")
        username_entry = tk.Entry(form_frame, width=30)
        username_entry.grid(row=1, column=0, pady=(0, 12))

        tk.Label(form_frame, text="Email", bg="#f4f6f8").grid(row=2, column=0, sticky="w")
        email_entry = tk.Entry(form_frame, width=30)
        email_entry.grid(row=3, column=0, pady=(0, 12))

        tk.Label(form_frame, text="Password", bg="#f4f6f8").grid(row=4, column=0, sticky="w")
        password_entry = tk.Entry(form_frame, show="*", width=30)
        password_entry.grid(row=5, column=0, pady=(0, 12))

        tk.Label(form_frame, text="Confirm Password", bg="#f4f6f8").grid(row=6, column=0, sticky="w")
        confirm_entry = tk.Entry(form_frame, show="*", width=30)
        confirm_entry.grid(row=7, column=0, pady=(0, 18))

        tk.Button(
            form_frame,
            text="Register",
            width=26,
            bg="#2563eb",
            fg="white",
            command=lambda: self._attempt_register(
                username_entry.get(), email_entry.get(), password_entry.get(), confirm_entry.get()
            ),
        ).grid(row=8, column=0)

        tk.Button(
            self.main_frame,
            text="Back to Login",
            width=26,
            bg="#6b7280",
            fg="white",
            command=self.login_screen,
        ).pack(pady=(16, 0))

    def _attempt_register(self, username: str, email: str, password: str, confirm: str) -> None:
        if password != confirm:
            messagebox.showwarning("Password mismatch", "Passwords do not match. Please try again.")
            return
        try:
            self.user_service.register_user(username, email, password)
        except ValueError as exc:
            messagebox.showerror("Registration failed", str(exc))
            return

        self.data_store.save_state(
            self.user_service,
            self.movie_service,
            self.showtime_service,
            self.ticket_service,
        )
        messagebox.showinfo("Registered", "Account created successfully. Please log in.")
        self.login_screen()

    def home_screen(self) -> None:
        self.clear()

        header = tk.Frame(self.main_frame, bg="#f4f6f8")
        header.pack(fill="x", padx=20, pady=(18, 10))

        tk.Label(
            header,
            text=f"Welcome, {self.current_user.name}",
            font=("Segoe UI", 16, "bold"),
            bg="#f4f6f8",
            fg="#111827",
        ).pack(side="left")
        tk.Label(
            header,
            text=f"{self.current_user.email}",
            font=("Segoe UI", 10),
            bg="#f4f6f8",
            fg="#6b7280",
        ).pack(side="left", padx=(12, 0))

        button_frame = tk.Frame(header, bg="#f4f6f8")
        button_frame.pack(side="right")

        tk.Button(button_frame, text="My Tickets", width=12, command=self.my_tickets_screen).pack(side="left", padx=6)
        tk.Button(button_frame, text="Logout", width=10, command=self.login_screen).pack(side="left")
        if self.is_admin:
            tk.Button(button_frame, text="Admin", width=10, command=self.admin_dashboard).pack(side="left", padx=6)

        body = tk.Frame(self.main_frame, bg="#f4f6f8")
        body.pack(fill="both", expand=True, padx=20, pady=10)

        tk.Label(
            body,
            text="Available Movies",
            font=("Segoe UI", 14, "bold"),
            bg="#f4f6f8",
            fg="#111827",
        ).pack(anchor="w", pady=(0, 12))

        date_frame = tk.Frame(body, bg="#f4f6f8")
        date_frame.pack(fill="x", pady=(0, 16))
        for show_date in self._next_seven_days():
            button_text = self._format_day_label(show_date)
            button_bg = "#2563eb" if show_date.isoformat() == self.selected_date else "#e5e7eb"
            button_fg = "white" if button_bg == "#2563eb" else "#111827"
            tk.Button(
                date_frame,
                text=button_text,
                bg=button_bg,
                fg=button_fg,
                width=10,
                command=lambda dt=show_date.isoformat(): self._select_day(dt),
            ).pack(side="left", padx=4)

        expired_count = self.showtime_service.remove_past_showtimes()
        if expired_count > 0:
            self.data_store.save_state(
                self.user_service,
                self.movie_service,
                self.showtime_service,
                self.ticket_service,
            )

        movies = self.movie_service.list_movies()
        if not movies:
            tk.Label(body, text="No movies available.", bg="#f4f6f8").pack()
            return

        for movie in movies:
            frame = tk.LabelFrame(body, text=f"{movie.title}", padx=12, pady=10, bg="#ffffff", fg="#111827")
            frame.pack(fill="x", pady=(0, 12))
            tk.Label(frame, text=movie.description, wraplength=680, justify="left", bg="#ffffff").pack(anchor="w")
            tk.Label(frame, text=f"Genre: {movie.genre}  •  Rating: {movie.age_rating}  •  Duration: {movie.duration_minutes} min", bg="#ffffff", fg="#4b5563").pack(anchor="w", pady=(4, 8))

            showtimes = self.showtime_service.list_showtimes_for_date(movie.movie_id, self.selected_date)
            if not showtimes:
                tk.Label(frame, text="No showtimes for this day.", bg="#ffffff", fg="#6b7280").pack(anchor="w", pady=(4, 0))
                continue

            row = tk.Frame(frame, bg="#ffffff")
            row.pack(fill="x")
            for showtime in showtimes:
                summary = f"{showtime.start_time}  ·  Theatre {showtime.theatre_number}  ·  {len(showtime.get_available_seats())} seats"
                tk.Button(
                    row,
                    text=summary,
                    width=30,
                    command=lambda st=showtime, mv=movie: self.select_showtime(mv, st),
                ).pack(side="left", padx=6, pady=4)

    def select_showtime(self, movie: Movie, showtime: Showtime) -> None:
        self.selected_movie = movie
        self.selected_showtime = showtime
        self.selected_seat_ids = []
        self.seat_buttons = {}
        self.seat_selection_screen()

    def _select_day(self, date_value: str) -> None:
        self.selected_date = date_value
        self.home_screen()

    def _next_seven_days(self) -> list[datetime.date]:
        today = datetime.date.today()
        return [today + datetime.timedelta(days=i) for i in range(7)]

    def _format_day_label(self, show_date: datetime.date) -> str:
        today = datetime.date.today()
        if show_date == today:
            return "Today"
        if show_date == today + datetime.timedelta(days=1):
            return "Tomorrow"
        return show_date.strftime("%a %d")

    def _confirm_remove_showtime(self, showtime_id: int) -> None:
        showtime = self.showtime_service.get_showtime(showtime_id)
        if not showtime:
            return
        if messagebox.askyesno("Remove showtime", f"Remove showtime {showtime.start_time} from theatre {showtime.theatre_number}?"):
            self.showtime_service.remove_showtime(showtime_id)
            self.data_store.save_state(
                self.user_service,
                self.movie_service,
                self.showtime_service,
                self.ticket_service,
            )
            self.admin_dashboard()

    def seat_selection_screen(self) -> None:
        self.clear()

        header = tk.Frame(self.main_frame, bg="#f4f6f8")
        header.pack(fill="x", padx=20, pady=(18, 10))
        tk.Button(header, text="Back", width=10, command=self.home_screen).pack(side="left")
        tk.Label(
            header,
            text=f"Select seats for {self.selected_movie.title}",
            font=("Segoe UI", 16, "bold"),
            bg="#f4f6f8",
            fg="#111827",
        ).pack(side="left", padx=24)

        info = tk.Label(
            self.main_frame,
            text=f"Showtime: {self.selected_showtime.start_time}  ·  Theatre {self.selected_showtime.theatre_number}",
            bg="#f4f6f8",
            fg="#475569",
            font=("Segoe UI", 11),
        )
        info.pack(anchor="w", padx=20)

        seat_frame = tk.Frame(self.main_frame, bg="#f4f6f8")
        seat_frame.pack(padx=20, pady=16)

        for index, seat in enumerate(self.selected_showtime.seats):
            row = index // 6
            col = index % 6
            btn = tk.Button(
                seat_frame,
                text=seat.seat_id,
                width=5,
                height=2,
                bg=self._seat_color(seat),
                command=lambda seat_id=seat.seat_id: self.toggle_seat(seat_id),
            )
            btn.grid(row=row, column=col, padx=6, pady=6)
            self.seat_buttons[seat.seat_id] = btn

        legend_frame = tk.Frame(self.main_frame, bg="#f4f6f8")
        legend_frame.pack(padx=20, pady=(0, 12))
        self._build_legend_item(legend_frame, "available", "Available")
        self._build_legend_item(legend_frame, "on_hold", "Selected")
        self._build_legend_item(legend_frame, "reserved", "Reserved")

        action_frame = tk.Frame(self.main_frame, bg="#f4f6f8")
        action_frame.pack(fill="x", padx=20, pady=10)

        tk.Button(action_frame, text="Continue to Payment", bg="#2563eb", fg="white", width=18, command=self.payment_screen).pack(side="left")
        tk.Button(action_frame, text="Cancel", width=14, command=self.home_screen).pack(side="left", padx=10)

    def _seat_color(self, seat: Seat) -> str:
        if seat.status == "reserved":
            return "lightgray"
        if seat.status == "on_hold":
            return "skyblue"
        return "lightgreen"

    def _build_legend_item(self, parent: tk.Frame, status: str, text: str) -> None:
        colors = {"available": "lightgreen", "on_hold": "skyblue", "reserved": "lightgray"}
        dot = tk.Label(parent, width=2, height=1, bg=colors[status], relief="groove")
        dot.pack(side="left", padx=(0, 4))
        tk.Label(parent, text=text, bg="#f4f6f8").pack(side="left", padx=(0, 18))

    def toggle_seat(self, seat_id: str) -> None:
        seat = self.selected_showtime.get_seat(seat_id)
        if seat is None:
            return
        if seat.status == "reserved":
            messagebox.showwarning("Seat unavailable", "This seat is already reserved.")
            return
        if seat_id in self.selected_seat_ids:
            self.selected_seat_ids.remove(seat_id)
            seat.mark_available()
        else:
            self.selected_seat_ids.append(seat_id)
            seat.mark_on_hold()
        self.seat_buttons[seat_id].config(bg=self._seat_color(seat))

    def payment_screen(self) -> None:
        if not self.selected_seat_ids:
            messagebox.showinfo("No seats selected", "Please select at least one seat before continuing.")
            return
        self.clear()

        header = tk.Frame(self.main_frame, bg="#f4f6f8")
        header.pack(fill="x", padx=20, pady=(18, 10))
        tk.Button(header, text="Back", width=10, command=self.seat_selection_screen).pack(side="left")
        tk.Label(
            header,
            text="Payment",
            font=("Segoe UI", 16, "bold"),
            bg="#f4f6f8",
            fg="#111827",
        ).pack(side="left", padx=24)

        details = tk.Frame(self.main_frame, bg="#ffffff", bd=1, relief="solid", padx=16, pady=16)
        details.pack(fill="x", padx=20, pady=10)

        tk.Label(details, text=f"Movie: {self.selected_movie.title}", bg="#ffffff", anchor="w").pack(fill="x")
        tk.Label(details, text=f"Showtime: {self.selected_showtime.start_time}", bg="#ffffff", anchor="w").pack(fill="x", pady=(4, 0))
        tk.Label(details, text=f"Seats: {', '.join(self.selected_seat_ids)}", bg="#ffffff", anchor="w").pack(fill="x", pady=(4, 0))

        tk.Label(details, text="Payment is a demo stub. Click confirm to complete booking and email your receipt.", bg="#ffffff", fg="#475569", wraplength=700, justify="left").pack(fill="x", pady=(12, 0))

        button_frame = tk.Frame(self.main_frame, bg="#f4f6f8")
        button_frame.pack(padx=20, pady=18)

        tk.Button(button_frame, text="Confirm Booking", bg="#16a34a", fg="white", width=18, command=self.confirm_booking).pack(side="left")
        tk.Button(button_frame, text="Cancel", width=14, command=self.home_screen).pack(side="left", padx=10)

    def confirm_booking(self) -> None:
        purchased_tickets = []
        for seat_id in list(self.selected_seat_ids):
            try:
                ticket, payment = self.ticket_service.purchase_ticket(self.current_user.user_id, self.selected_showtime, seat_id)
                purchased_tickets.append(ticket)
            except ValueError as exc:
                messagebox.showerror("Booking failed", str(exc))
                return

        self.selected_seat_ids = []
        self.data_store.save_state(
            self.user_service,
            self.movie_service,
            self.showtime_service,
            self.ticket_service,
        )
        self._send_receipt(purchased_tickets)
        self._purchase_confirmation_screen(purchased_tickets)

    def _purchase_confirmation_screen(self, tickets: list) -> None:
        self.clear()
        header = tk.Frame(self.main_frame, bg="#f4f6f8")
        header.pack(fill="x", padx=20, pady=(18, 10))
        tk.Label(
            header,
            text="Booking Confirmed",
            font=("Segoe UI", 18, "bold"),
            bg="#f4f6f8",
            fg="#111827",
        ).pack(side="left")

        body = tk.Frame(self.main_frame, bg="#f4f6f8")
        body.pack(fill="both", expand=True, padx=20, pady=10)

        for ticket in tickets:
            showtime = self.showtime_service.get_showtime(ticket.showtime_id)
            movie = self.movie_service.get_movie(showtime.movie_id) if showtime else None
            text = f"Ticket #{ticket.ticket_id}: {movie.title if movie else 'Unknown'} — Seat {ticket.seat_id} @ {showtime.start_time if showtime else 'Unknown'}"
            tk.Label(body, text=text, bg="#f4f6f8", anchor="w").pack(fill="x", pady=4)

        tk.Label(body, text=f"A receipt has been sent to {self.current_user.email}.", bg="#f4f6f8", fg="#475569").pack(pady=(12, 4))
        tk.Button(body, text="Return Home", bg="#2563eb", fg="white", width=20, command=self.home_screen).pack(pady=18)

    def _send_receipt(self, tickets: list) -> None:
        receipt_lines = [
            f"Receipt for {self.current_user.name} <{self.current_user.email}>",
            "---",
        ]
        for ticket in tickets:
            showtime = self.showtime_service.get_showtime(ticket.showtime_id)
            movie = self.movie_service.get_movie(showtime.movie_id) if showtime else None
            receipt_lines.append(
                f"Ticket #{ticket.ticket_id}: {movie.title if movie else 'Unknown'} | Seat {ticket.seat_id} | {showtime.start_time if showtime else 'Unknown'}"
            )
        receipt_lines.append("---")
        receipt_text = "\n".join(receipt_lines)
        print(f"Sending receipt to {self.current_user.email}:\n{receipt_text}")

    def my_tickets_screen(self) -> None:
        self.clear()

        header = tk.Frame(self.main_frame, bg="#f4f6f8")
        header.pack(fill="x", padx=20, pady=(18, 10))
        tk.Button(header, text="Back", width=10, command=self.home_screen).pack(side="left")
        tk.Label(
            header,
            text="My Tickets",
            font=("Segoe UI", 16, "bold"),
            bg="#f4f6f8",
            fg="#111827",
        ).pack(side="left", padx=24)

        tickets = self.ticket_service.list_tickets_for_user(self.current_user.user_id)
        content = tk.Frame(self.main_frame, bg="#f4f6f8")
        content.pack(fill="both", expand=True, padx=20, pady=10)

        if not tickets:
            tk.Label(content, text="You have no purchased tickets yet.", bg="#f4f6f8", fg="#475569").pack()
            return

        for ticket in tickets:
            showtime = self.showtime_service.get_showtime(ticket.showtime_id)
            movie = self.movie_service.get_movie(showtime.movie_id) if showtime else None
            text = f"Ticket #{ticket.ticket_id}: {movie.title if movie else 'Unknown'} — Seat {ticket.seat_id} @ {showtime.start_time if showtime else 'Unknown'}"
            tk.Label(content, text=text, bg="#ffffff", bd=1, relief="solid", padx=10, pady=10).pack(fill="x", pady=6)

    def admin_dashboard(self) -> None:
        self.clear()

        header = tk.Frame(self.main_frame, bg="#f4f6f8")
        header.pack(fill="x", padx=20, pady=(18, 10))
        tk.Button(header, text="Back", width=10, command=self.home_screen).pack(side="left")
        tk.Label(
            header,
            text="Admin Dashboard",
            font=("Segoe UI", 16, "bold"),
            bg="#f4f6f8",
            fg="#111827",
        ).pack(side="left", padx=24)

        body = tk.Frame(self.main_frame, bg="#f4f6f8")
        body.pack(fill="both", expand=True, padx=20, pady=10)

        tk.Button(body, text="Add New Movie", width=20, command=self.add_movie_screen).pack(pady=8)
        tk.Button(body, text="Add New Showtime", width=20, command=self.add_showtime_screen).pack(pady=8)

        tk.Label(body, text="Current movies and showtimes:", bg="#f4f6f8", fg="#111827", font=("Segoe UI", 12, "bold")).pack(anchor="w", pady=(18, 10))
        for movie in self.movie_service.list_movies():
            frame = tk.LabelFrame(body, text=movie.title, bg="#ffffff", padx=10, pady=8)
            frame.pack(fill="x", pady=6)
            showtimes = self.showtime_service.list_showtimes_for_movie(movie.movie_id)
            for showtime in showtimes:
                row = tk.Frame(frame, bg="#ffffff")
                row.pack(fill="x", pady=2)
                tk.Label(row, text=f"{showtime.start_time}  ·  Theatre {showtime.theatre_number}  ·  Seats {len(showtime.seats)}", bg="#ffffff").pack(side="left")
                tk.Button(row, text="Remove", bg="#ef4444", fg="white", width=10, command=lambda st_id=showtime.showtime_id: self._confirm_remove_showtime(st_id)).pack(side="right")

    def add_movie_screen(self) -> None:
        self.clear()

        header = tk.Frame(self.main_frame, bg="#f4f6f8")
        header.pack(fill="x", padx=20, pady=(18, 10))
        tk.Button(header, text="Back", width=10, command=self.admin_dashboard).pack(side="left")
        tk.Label(
            header,
            text="Add Movie",
            font=("Segoe UI", 16, "bold"),
            bg="#f4f6f8",
            fg="#111827",
        ).pack(side="left", padx=24)

        form = tk.Frame(self.main_frame, bg="#f4f6f8")
        form.pack(fill="x", padx=20, pady=10)

        labels = ["Title", "Description", "Genre", "Age Rating", "Duration (min)", "Release Date"]
        entries = {}
        for index, label_text in enumerate(labels):
            tk.Label(form, text=label_text, bg="#f4f6f8").grid(row=index, column=0, sticky="w", pady=6)
            entry = tk.Entry(form, width=44)
            entry.grid(row=index, column=1, pady=6, padx=10)
            entries[label_text] = entry

        tk.Button(
            form,
            text="Create Movie",
            bg="#2563eb",
            fg="white",
            command=lambda: self._submit_new_movie(entries),
        ).grid(row=len(labels), column=0, columnspan=2, pady=16)

    def _submit_new_movie(self, entries: dict) -> None:
        title = entries["Title"].get().strip()
        description = entries["Description"].get().strip()
        genre = entries["Genre"].get().strip()
        age_rating = entries["Age Rating"].get().strip()
        duration = entries["Duration (min)"].get().strip()
        release_date = entries["Release Date"].get().strip()

        if not title or not duration or not release_date:
            messagebox.showwarning("Missing fields", "Title, duration, and release date are required.")
            return

        try:
            duration_minutes = int(duration)
        except ValueError:
            messagebox.showwarning("Invalid duration", "Duration must be a whole number.")
            return

        movie_id = max(self.movie_service.movies.keys(), default=0) + 1
        self.movie_service.add_movie(
            Movie(
                movie_id=movie_id,
                title=title,
                description=description,
                age_rating=age_rating or "PG",
                duration_minutes=duration_minutes,
                release_date=release_date,
                genre=genre or "General",
            )
        )
        self.data_store.save_state(
            self.user_service,
            self.movie_service,
            self.showtime_service,
            self.ticket_service,
        )
        messagebox.showinfo("Movie added", f"{title} added successfully.")
        self.admin_dashboard()

    def _on_close(self) -> None:
        self.data_store.save_state(
            self.user_service,
            self.movie_service,
            self.showtime_service,
            self.ticket_service,
        )
        self.root.destroy()

    def add_showtime_screen(self) -> None:
        self.clear()

        header = tk.Frame(self.main_frame, bg="#f4f6f8")
        header.pack(fill="x", padx=20, pady=(18, 10))
        tk.Button(header, text="Back", width=10, command=self.admin_dashboard).pack(side="left")
        tk.Label(
            header,
            text="Add Showtime",
            font=("Segoe UI", 16, "bold"),
            bg="#f4f6f8",
            fg="#111827",
        ).pack(side="left", padx=24)

        form = tk.Frame(self.main_frame, bg="#f4f6f8")
        form.pack(fill="x", padx=20, pady=10)

        movies = self.movie_service.list_movies()
        if not movies:
            tk.Label(form, text="Add a movie before creating a showtime.", bg="#f4f6f8").pack()
            return

        movie_options = {f"{movie.title} ({movie.movie_id})": movie.movie_id for movie in movies}
        movie_choice = tk.StringVar(value=next(iter(movie_options)))

        tk.Label(form, text="Movie", bg="#f4f6f8").grid(row=0, column=0, sticky="w", pady=6)
        tk.OptionMenu(form, movie_choice, *movie_options.keys()).grid(row=0, column=1, pady=6, padx=10, sticky="ew")

        tk.Label(form, text="Start Time", bg="#f4f6f8").grid(row=1, column=0, sticky="w", pady=6)
        start_entry = tk.Entry(form, width=44)
        start_entry.grid(row=1, column=1, pady=6, padx=10)
        start_entry.insert(0, "2026-07-12 18:00")

        tk.Label(form, text="Theatre #", bg="#f4f6f8").grid(row=2, column=0, sticky="w", pady=6)
        theatre_entry = tk.Entry(form, width=44)
        theatre_entry.grid(row=2, column=1, pady=6, padx=10)
        theatre_entry.insert(0, "1")

        tk.Label(form, text="Seat count", bg="#f4f6f8").grid(row=3, column=0, sticky="w", pady=6)
        seat_entry = tk.Entry(form, width=44)
        seat_entry.grid(row=3, column=1, pady=6, padx=10)
        seat_entry.insert(0, "18")

        tk.Button(
            form,
            text="Create Showtime",
            bg="#2563eb",
            fg="white",
            command=lambda: self._submit_new_showtime(movie_options[movie_choice.get()], start_entry.get(), theatre_entry.get(), seat_entry.get()),
        ).grid(row=4, column=0, columnspan=2, pady=16)

    def _submit_new_showtime(self, movie_id: int, start_time: str, theatre: str, seat_count: str) -> None:
        if not start_time or not theatre or not seat_count:
            messagebox.showwarning("Missing fields", "Start time, theatre number, and seat count are required.")
            return
        try:
            theatre_number = int(theatre)
            seats = int(seat_count)
        except ValueError:
            messagebox.showwarning("Invalid values", "Theatre number and seat count must be numbers.")
            return

        showtime_id = max(self.showtime_service.showtimes.keys(), default=0) + 1
        self.showtime_service.add_showtime(
            Showtime(
                showtime_id=showtime_id,
                movie_id=movie_id,
                theatre_number=theatre_number,
                start_time=start_time,
                seats=self._build_seats(seats),
            )
        )
        self.data_store.save_state(
            self.user_service,
            self.movie_service,
            self.showtime_service,
            self.ticket_service,
        )
        messagebox.showinfo("Showtime added", "Showtime was added successfully.")
        self.admin_dashboard()


if __name__ == "__main__":
    root = tk.Tk()
    app = CinemaAppGUI(root)
    root.mainloop()
